"""Tests for the solution classes."""

import os
import unittest

from vstools import readers
from vstools import resources
from vstools import solutions

from tests import test_lib


class RecordingVSSolution(solutions.VSSolution):
    """Visual Studio solution for testing that records the written projects.

    Attributes:
      solution_file_reader (VS2008SolutionFileReader): solution file reader.
      written_projects (list[VSProjectInformation]): written projects.
    """

    def __init__(self, **keyword_arguments):
        """Initializes a Visual Studio solution for testing.

        Args:
          keyword_arguments (dict[str, object]): arguments of the solution.
        """
        super().__init__(**keyword_arguments)
        self.solution_file_reader = readers.VS2008SolutionFileReader()
        self.written_projects = []

    def _GetSolutionFileReader(self, input_version):
        """Retrieves a solution file reader that is not shared.

        Args:
          input_version (str): input version of the Visual Studio solution.

        Returns:
          VS2008SolutionFileReader: solution file reader.
        """
        return self.solution_file_reader

    def _WriteProject(
        self,
        output_version,
        solution_project,
        project_information,
        solution_projects_by_guid,
    ):
        """Records a project instead of writing it.

        Args:
          output_version (str): output Visual Studio version.
          solution_project (VSSolutionProject): project.
          project_information (VSProjectInformation): project information.
          solution_projects_by_guid (dict[str, VSSolutionProject]): projects
              per lower case GUID.
        """
        self.written_projects.append(project_information)


class VSSolutionTest(test_lib.BaseTestCase):
    """Visual Studio solution tests."""

    # pylint: disable=protected-access

    def _ConvertSingleProject(
        self, name, configuration_name="Release", with_dokany=False, **attributes
    ):
        """Converts a project with a single configuration.

        Args:
          name (str): name of the project.
          configuration_name (Optional[str]): name of the configuration.
          with_dokany (Optional[bool]): True if DokanY should be used.
          attributes (dict[str, object]): values of the configuration attributes.

        Returns:
          VSProjectConfiguration: converted Win32 project configuration.
        """
        solution_project, project_configurations = self._CreateProject(
            name,
            "1-2-3-4-5",
            configuration_name=configuration_name,
            linker_values_set=True,
            **attributes,
        )

        solution = RecordingVSSolution(
            python_path="C:\\NewPython", with_dokany=with_dokany
        )
        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateVS2008Solution(
                temp_directory, "test", [(solution_project, project_configurations)]
            )
            result = solution._ConvertProject(
                "2008", temp_directory, "2010", solution_project, {}
            )

        self.assertTrue(result)
        self.assertEqual(len(solution.written_projects), 1)

        project_information = solution.written_projects[0]
        configurations = project_information.configurations
        self.assertEqual(configurations.platforms, ["Win32", "x64"])

        return configurations.GetByIdentifier(configuration_name, "Win32")

    def _ConvertSolution(self, solution, output_version):
        """Converts a solution with a library, a tool and a Python module.

        Args:
          solution (VSSolution): solution.
          output_version (str): output Visual Studio version.

        Returns:
          dict[str, str]: content of the output files per relative path.
        """
        library_project = self._CreateProject(
            "libtest", "AAAAAAAA-0000-0000-0000-000000000001", output_type="4"
        )
        tool_project = self._CreateProject(
            "testinfo", "AAAAAAAA-0000-0000-0000-000000000002", output_type="1"
        )
        tool_project[0].AddDependency(library_project[0].guid)
        python_project = self._CreateProject(
            "pytest", "AAAAAAAA-0000-0000-0000-000000000003", output_type="2"
        )

        with test_lib.TempDirectory() as temp_directory:
            solution_path = test_lib.CreateVS2008Solution(
                temp_directory, "test", [library_project, tool_project, python_project]
            )
            with test_lib.ChangeDirectory(temp_directory):
                self.assertTrue(solution.Convert(solution_path, output_version))
                return test_lib.ReadTextFiles(f"vs{output_version:s}")

    def _CreateProject(self, name, guid, configuration_name="Release", **attributes):
        """Creates a solution project and its project configurations.

        Args:
          name (str): name of the project.
          guid (str): identifier of the project.
          configuration_name (Optional[str]): name of the configuration.
          attributes (dict[str, object]): values of the configuration attributes.

        Returns:
          tuple[VSSolutionProject, VSConfigurations]: solution project and project
              configurations.
        """
        solution_project = resources.VSSolutionProject(
            name, f"{name:s}\\{name:s}", guid
        )
        project_configurations = test_lib.CreateProjectConfigurations(
            [configuration_name], ["Win32"], **attributes
        )
        return solution_project, project_configurations

    def testGetProjectFilename(self):
        """Tests the _GetProjectFilename function."""
        solution = solutions.VSSolution()

        project_filename = solution._GetProjectFilename("2008", "test")
        self.assertEqual(project_filename, "test.vcproj")

        project_filename = solution._GetProjectFilename("2010", "test")
        self.assertEqual(project_filename, "test.vcxproj")

        project_filename = solution._GetProjectFilename("bogus", "test")
        self.assertIsNone(project_filename)

    def testGetProjectFileReader(self):
        """Tests the _GetProjectFileReader function."""
        solution = solutions.VSSolution()

        project_file_reader = solution._GetProjectFileReader("2008")
        self.assertIsNotNone(project_file_reader)

        project_file_reader = solution._GetProjectFileReader("2010")
        self.assertIsNotNone(project_file_reader)

        project_file_reader = solution._GetProjectFileReader("2012")
        self.assertIsNotNone(project_file_reader)

        project_file_reader = solution._GetProjectFileReader("2013")
        self.assertIsNotNone(project_file_reader)

        project_file_reader = solution._GetProjectFileReader("2015")
        self.assertIsNotNone(project_file_reader)

        project_file_reader = solution._GetProjectFileReader("bogus")
        self.assertIsNone(project_file_reader)

    def testGetProjectFileWriter(self):
        """Tests the _GetProjectFileWriter function."""
        solution = solutions.VSSolution()

        project_file_writer = solution._GetProjectFileWriter("2008")
        self.assertIsNotNone(project_file_writer)

        project_file_writer = solution._GetProjectFileWriter("2010")
        self.assertIsNotNone(project_file_writer)

        project_file_writer = solution._GetProjectFileWriter("2012")
        self.assertIsNotNone(project_file_writer)

        project_file_writer = solution._GetProjectFileWriter("2013")
        self.assertIsNotNone(project_file_writer)

        project_file_writer = solution._GetProjectFileWriter("2015")
        self.assertIsNotNone(project_file_writer)

        project_file_writer = solution._GetProjectFileWriter("bogus")
        self.assertIsNone(project_file_writer)

    def testGetSolutionFileReader(self):
        """Tests the _GetSolutionFileReader function."""
        solution = solutions.VSSolution()

        solution_file_reader = solution._GetSolutionFileReader("2008")
        self.assertIsNotNone(solution_file_reader)

        solution_file_reader = solution._GetSolutionFileReader("2010")
        self.assertIsNotNone(solution_file_reader)

        solution_file_reader = solution._GetSolutionFileReader("2012")
        self.assertIsNotNone(solution_file_reader)

        solution_file_reader = solution._GetSolutionFileReader("2013")
        self.assertIsNotNone(solution_file_reader)

        solution_file_reader = solution._GetSolutionFileReader("2015")
        self.assertIsNotNone(solution_file_reader)

        solution_file_reader = solution._GetSolutionFileReader("bogus")
        self.assertIsNone(solution_file_reader)

    def testGetSolutionFileWriter(self):
        """Tests the _GetSolutionFileWriter function."""
        solution = solutions.VSSolution()

        solution_file_writer = solution._GetSolutionFileWriter("2008")
        self.assertIsNotNone(solution_file_writer)

        solution_file_writer = solution._GetSolutionFileWriter("2010")
        self.assertIsNotNone(solution_file_writer)

        solution_file_writer = solution._GetSolutionFileWriter("2012")
        self.assertIsNotNone(solution_file_writer)

        solution_file_writer = solution._GetSolutionFileWriter("2013")
        self.assertIsNotNone(solution_file_writer)

        solution_file_writer = solution._GetSolutionFileWriter("2015")
        self.assertIsNotNone(solution_file_writer)

        solution_file_writer = solution._GetSolutionFileWriter("bogus")
        self.assertIsNone(solution_file_writer)

    def testConvertProjectOfMountTool(self):
        """Tests the _ConvertProject function on a mount tool."""
        project_configuration = self._ConvertSingleProject(
            "testmount",
            additional_dependencies=[
                "..\\..\\..\\dokan\\msvscpp\\$(ConfigurationName)\\dokan.lib"
            ],
            include_directories=["..\\..\\..\\dokan\\dokan"],
        )

        self.assertEqual(
            project_configuration.include_directories, ["..\\..\\..\\dokan\\dokan"]
        )
        self.assertEqual(
            project_configuration.additional_dependencies,
            [
                "..\\..\\..\\dokan\\msvscpp\\"
                "$(ConfigurationName)\\$(Platform)\\dokan.lib"
            ],
        )

    def testConvertProjectOfMountToolWithDokany(self):
        """Tests the _ConvertProject function on a mount tool with DokanY."""
        for configuration_name, expected_directory in (
            ("Release", "Release"),
            ("VSDebug", "Debug"),
            ("Other", "$(ConfigurationName)"),
        ):
            project_configuration = self._ConvertSingleProject(
                "testmount",
                configuration_name=configuration_name,
                with_dokany=True,
                additional_dependencies=[
                    "..\\..\\..\\dokan\\msvscpp\\$(ConfigurationName)\\dokan.lib"
                ],
                include_directories=["..\\..\\..\\dokan\\dokan"],
            )

            self.assertEqual(
                project_configuration.include_directories,
                ["..\\..\\..\\dokany\\dokan", "..\\..\\..\\dokany\\sys"],
            )
            self.assertEqual(
                project_configuration.additional_dependencies,
                [
                    "..\\..\\..\\dokany\\dokan\\$(Platform)\\"
                    f"{expected_directory:s}\\dokan1.lib"
                ],
            )

    def testConvertProjectOfPythonModule(self):
        """Tests the _ConvertProject function on a Python module."""
        for python_version in ("27", "310"):
            project_configuration = self._ConvertSingleProject(
                "pytest",
                include_directories=["a", f"C:\\Python{python_version:s}\\include"],
                library_directories=[f"C:\\Python{python_version:s}\\libs", "b"],
            )

            self.assertEqual(
                project_configuration.include_directories,
                ["a", "C:\\NewPython\\include"],
            )
            # The 2008 writer adds the output directory before these directories.
            self.assertEqual(
                project_configuration.library_directories[-2:],
                ["b", "C:\\NewPython\\libs"],
            )

    def testConvertProjectWithoutProject(self):
        """Tests the _ConvertProject function without a project or project file."""
        solution = RecordingVSSolution()

        result = solution._ConvertProject("2008", "", "2010", None, {})
        self.assertFalse(result)

        solution_project = resources.VSSolutionProject("test", "test\\test", "1")
        with test_lib.TempDirectory() as temp_directory:
            result = solution._ConvertProject(
                "2008", temp_directory, "2010", solution_project, {}
            )

        self.assertFalse(result)
        self.assertEqual(solution.written_projects, [])

    def testConvertProjectWithUnsupportedHeader(self):
        """Tests the _ConvertProject function with an unsupported project file."""
        solution = RecordingVSSolution()
        solution_project = resources.VSSolutionProject("test", "test\\test", "1")

        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateFiles(temp_directory, {"test/test.vcproj": ["bogus"]})

            result = solution._ConvertProject(
                "2008", temp_directory, "2010", solution_project, {}
            )
            # The function does not close the file on error.
            solution._GetProjectFileReader("2008").Close()

        self.assertFalse(result)
        self.assertEqual(solution.written_projects, [])

    def testGetSolutionFilename(self):
        """Tests the _GetSolutionFilename function."""
        solution = solutions.VSSolution()

        self.assertEqual(solution._GetSolutionFilename("test", "2022"), "test.sln")
        self.assertEqual(solution._GetSolutionFilename("test", "2026"), "test.slnx")

    def testWriteProject(self):
        """Tests the _WriteProject function."""
        solution = solutions.VSSolution()
        solution_project, project_configurations = self._CreateProject(
            "test", "abcd", output_type="4"
        )
        solution_project.AddDependency("ef01")
        dependency_project = resources.VSSolutionProject("other", "other", "ef01")

        project_information = resources.VSProjectInformation()
        project_information.configurations = project_configurations
        project_information.guid = "abcd"
        project_information.source_files = ["a.c"]

        with test_lib.TempDirectory() as temp_directory:
            with test_lib.ChangeDirectory(temp_directory):
                os.mkdir("vs2010")
                solution._WriteProject(
                    "2010",
                    solution_project,
                    project_information,
                    {"ef01": dependency_project},
                )
                data = test_lib.ReadTextFile(
                    os.path.join("vs2010", "test", "test.vcxproj")
                )

        self.assertIn("<ProjectGuid>{abcd}</ProjectGuid>", data)
        self.assertIn("<ConfigurationType>StaticLibrary</ConfigurationType>", data)
        self.assertIn('<ProjectConfiguration Include="Release|Win32">', data)
        self.assertIn('<ClCompile Include="a.c" />', data)
        self.assertIn('<ProjectReference Include="..\\other.vcxproj">', data)
        self.assertTrue(data.endswith("</Project>"))

    def testWriteSolution(self):
        """Tests the _WriteSolution function."""
        solution = solutions.VSSolution()
        solution_projects = [resources.VSSolutionProject("test", "test\\test", "abcd")]
        solution_configurations = resources.VSConfigurations()
        solution_configurations.Append(
            resources.VSSolutionConfiguration(name="Release", platform="Win32")
        )

        with test_lib.TempDirectory() as temp_directory:
            with test_lib.ChangeDirectory(temp_directory):
                for output_version, filename in (
                    ("2010", "test.sln"),
                    ("2026", "test.slnx"),
                ):
                    solution._WriteSolution(
                        filename,
                        output_version,
                        solution_projects,
                        solution_configurations,
                    )

                sln_data = test_lib.ReadTextFile(os.path.join("vs2010", "test.sln"))
                slnx_data = test_lib.ReadTextFile(os.path.join("vs2026", "test.slnx"))

        # Projects precede the configurations in .sln but not in .slnx files.
        self.assertLess(sln_data.index("Project("), sln_data.index("Global"))
        self.assertLess(
            slnx_data.index("<Configurations>"), slnx_data.index("<Project Path=")
        )
        self.assertTrue(slnx_data.startswith("<Solution>\n"))
        self.assertTrue(slnx_data.endswith("</Solution>\n"))

    def testConvert(self):
        """Tests the Convert function."""
        output_files = self._ConvertSolution(solutions.VSSolution(), "2010")

        expected_paths = [
            "libtest/libtest.vcxproj",
            "pytest/pytest.vcxproj",
            "test.sln",
            "testinfo/testinfo.vcxproj",
        ]
        self.assertEqual(sorted(output_files), expected_paths)

        solution_data = output_files["test.sln"]
        self.assertIn("Format Version 11.00", solution_data)
        self.assertIn("Release|x64 = Release|x64", solution_data)
        self.assertIn('"libtest\\libtest.vcxproj"', solution_data)

        project_data = output_files["testinfo/testinfo.vcxproj"]
        self.assertIn('Include="Release|x64"', project_data)
        self.assertIn('<ClCompile Include="testinfo.c" />', project_data)
        self.assertIn(
            '<ProjectReference Include="..\\libtest\\libtest.vcxproj">', project_data
        )

    def testConvertWithoutX64AndPythonDll(self):
        """Tests the Convert function without x64 and Python module DLL."""
        solution = solutions.VSSolution(
            extend_with_x64=False, generate_python_dll=False
        )
        output_files = self._ConvertSolution(solution, "2008")

        expected_paths = [
            "libtest/libtest.vcproj",
            "test.sln",
            "testinfo/testinfo.vcproj",
        ]
        self.assertEqual(sorted(output_files), expected_paths)
        self.assertNotIn("pytest", output_files["test.sln"])
        self.assertNotIn("x64", output_files["test.sln"])
        self.assertNotIn("x64", output_files["testinfo/testinfo.vcproj"])

    def testConvertWithoutPythonModule(self):
        """Tests the Convert function on a solution without a Python module."""
        library_project = self._CreateProject("libtest", "1-2-3-4-5")
        solution = solutions.VSSolution(generate_python_dll=False)

        with test_lib.TempDirectory() as temp_directory:
            solution_path = test_lib.CreateVS2008Solution(
                temp_directory, "test", [library_project]
            )
            with test_lib.ChangeDirectory(temp_directory):
                result = solution.Convert(solution_path, "2010")
                project_exists = os.path.exists(
                    os.path.join("vs2010", "libtest", "libtest.vcxproj")
                )

        self.assertTrue(result)
        self.assertTrue(project_exists)

    def testConvertWithMissingProjectFile(self):
        """Tests the Convert function with a missing project file."""
        projects = [
            self._CreateProject("first", "1-2-3-4-1"),
            self._CreateProject("second", "1-2-3-4-2"),
        ]
        solution = solutions.VSSolution()

        with test_lib.TempDirectory() as temp_directory:
            solution_path = test_lib.CreateVS2008Solution(
                temp_directory, "test", projects
            )
            os.remove(os.path.join(temp_directory, "first", "first.vcproj"))

            with test_lib.ChangeDirectory(temp_directory):
                result = solution.Convert(solution_path, "2010")
                second_exists = os.path.exists(os.path.join("vs2010", "second"))

        self.assertFalse(result)
        # The conversion stops at the first failure.
        self.assertFalse(second_exists)

    def testConvertWithUnsupportedSolution(self):
        """Tests the Convert function with a missing or unsupported solution."""
        solution = RecordingVSSolution()

        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateFiles(temp_directory, {"test.sln": ["bogus"]})

            with test_lib.ChangeDirectory(temp_directory):
                self.assertFalse(solution.Convert("missing.sln", "2010"))
                self.assertFalse(solution.Convert("test.sln", "2010"))
                # The function does not close the file on error.
                solution.solution_file_reader.Close()

                self.assertFalse(os.path.exists("vs2010"))


if __name__ == "__main__":
    unittest.main()
