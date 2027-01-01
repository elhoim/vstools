"""Tests for the project and solution file reader classes."""

import io
import unittest

from vstools import readers
from vstools import resources

from tests import test_lib


class FileReaderTest(test_lib.BaseTestCase):
    """File reader tests."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_reader = readers.FileReader()
        self.assertIsNotNone(file_reader)

    @test_lib.skipUnlessHasTestFile(["2008.sln"])
    def testReadBinaryData(self):
        """Tests the _ReadBinaryData function."""
        file_reader = readers.FileReader()

        path = self._GetTestFilePath(["2008.sln"])
        file_reader.Open(path)

        binary_data = file_reader._ReadBinaryData(5)
        self.assertEqual(binary_data, b"\xef\xbb\xbf\r\n")

        file_reader.Close()

    @test_lib.skipUnlessHasTestFile(["2008.vcproj"])
    def testReadLine(self):
        """Tests the _ReadLine function."""
        file_reader = readers.FileReader()

        path = self._GetTestFilePath(["2008.vcproj"])
        file_reader.Open(path)

        file_reader._ReadLine()

        line_look_ahead = file_reader._ReadLine(look_ahead=True)
        line = file_reader._ReadLine()
        self.assertEqual(line, line_look_ahead)

        file_reader.Close()

    @test_lib.skipUnlessHasTestFile(["2008.vcproj"])
    def testOpenClose(self):
        """Tests the Open and Close functions."""
        file_reader = readers.FileReader()

        path = self._GetTestFilePath(["2008.vcproj"])
        file_reader.Open(path)

        file_reader.Close()


class VS2008ProjectFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2008 project file reader tests."""

    # pylint: disable=protected-access

    def _CreateFileReader(self, lines):
        """Creates a project file reader of lines of text.

        Args:
          lines (list[str]): lines of text.

        Returns:
          VS2008ProjectFileReader: project file reader.
        """
        file_reader = readers.VS2008ProjectFileReader()
        file_reader._file = io.BytesIO("\r\n".join(lines).encode("utf-8"))
        return file_reader

    # TODO: add tests for _ParseConfigurationOption function.

    def testParseConfigurationOption(self):
        """Tests the _ParseConfigurationOption function."""
        project_configuration = resources.VSProjectConfiguration()

        file_reader = readers.VS2008ProjectFileReader()

        line = 'Optimization="0"'
        file_reader._ParseConfigurationOption(
            project_configuration, "Optimization", "optimization", line
        )
        self.assertEqual(project_configuration.optimization, "0")

    def testParseConfigurationOptions(self):
        """Tests the _ParseConfigurationOptions function."""
        project_configuration = resources.VSProjectConfiguration()

        file_reader = readers.VS2008ProjectFileReader()

        configuration_options = {"Optimization": "optimization"}

        line = 'Optimization="0"'
        file_reader._ParseConfigurationOptions(
            project_configuration, configuration_options, line
        )
        self.assertEqual(project_configuration.optimization, "0")

    def testReadConfiguration(self):
        """Tests the _ReadConfiguration function."""
        test_data = [
            '                        Name="Release|Win32"',
            (
                "                        OutputDirectory="
                '"$(SolutionDir)$(ConfigurationName)"'
            ),
            '                        IntermediateDirectory="$(ConfigurationName)"',
            '                        ConfigurationType="2"',
            '                        CharacterSet="1"',
            "                        >",
            "                </Configuration>",
        ]

        file_reader = readers.VS2008ProjectFileReader()

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)

        project_configuration = file_reader._ReadConfiguration("<Configuration")
        self.assertIsNotNone(project_configuration)

        self.assertEqual(project_configuration.character_set, "1")
        self.assertEqual(project_configuration.output_type, "2")

        project_configuration = file_reader._ReadConfiguration("")
        self.assertIsNone(project_configuration)

    def testReadFiles(self):
        """Tests the _ReadFiles function."""
        test_data = [
            "        <Files>",
            "                <Filter",
            '                        Name="Source Files"',
            (
                "                        Filter="
                '"cpp;c;cc;cxx;def;odl;idl;hpj;bat;asm;asmx"'
            ),
            (
                "                        UniqueIdentifier="
                '"{4FC737F1-C7A5-4376-A066-2A32D752A2FF}"'
            ),
            "                        >",
            "                        <File",
            '                                RelativePath="test.c"',
            "                                >",
            "                        </File>",
            "                </Filter>",
            "        </Files>",
        ]

        project_information = resources.VSProjectInformation()

        file_reader = readers.VS2008ProjectFileReader()

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        file_reader._ReadFiles(project_information)

    def testReadProjectInformation(self):
        """Tests the _ReadProjectInformation function."""
        test_data = [
            '        Name="libcerror"',
            '        ProjectGUID="{C42F5217-137D-4F10-9D6A-3C6D44E43453}"',
            '        RootNamespace="libcerror"',
            '        TargetFrameworkVersion="131072"',
            "        >",
        ]

        project_information = resources.VSProjectInformation()

        file_reader = readers.VS2008ProjectFileReader()

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        file_reader._ReadProjectInformation(project_information)

    def testReadHeader(self):
        """Tests the ReadHeader function."""
        test_data = [
            '<?xml version="1.0" encoding="Windows-1252"?>',
            "<VisualStudioProject",
            '        ProjectType="Visual C++"',
            '        Version="9,00"',
        ]

        file_reader = readers.VS2008ProjectFileReader()

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        result = file_reader.ReadHeader()
        self.assertTrue(result)

        test_data[3] = ""

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        result = file_reader.ReadHeader()
        self.assertFalse(result)

        test_data[2] = ""

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        result = file_reader.ReadHeader()
        self.assertFalse(result)

        test_data[1] = ""

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        result = file_reader.ReadHeader()
        self.assertFalse(result)

        test_data[0] = ""

        file_data = "\n".join(test_data).encode("utf-8")
        file_reader._file = io.BytesIO(file_data)
        result = file_reader.ReadHeader()
        self.assertFalse(result)

    @test_lib.skipUnlessHasTestFile(["2008.vcproj"])
    def testReadProject(self):
        """Tests the ReadProject function."""
        file_reader = readers.VS2008ProjectFileReader()

        path = self._GetTestFilePath(["2008.vcproj"])
        file_reader.Open(path)

        file_reader.ReadHeader()
        file_reader.ReadProject()

        file_reader.Close()

    def testReadConfigurationWithTools(self):
        """Tests the _ReadConfiguration function with tools."""
        file_reader = self._CreateFileReader(
            [
                '\t\t\tName="Release|Win32"',
                '\t\t\tConfigurationType="2"',
                '\t\t\tManagedExtensions="1"',
                '\t\t\tWholeProgramOptimization="1"',
                "\t\t\t>",
                "\t\t\t<Tool",
                '\t\t\t\tName="VCCustomBuildTool"',
                "\t\t\t/>",
                "\t\t\t<Tool",
                '\t\t\t\tName="VCCLCompilerTool"',
                '\t\t\t\tAdditionalIncludeDirectories="..\\a;..\\b"',
                '\t\t\t\tPreprocessorDefinitions="WIN32;NDEBUG"',
                '\t\t\t\tWarningLevel="4"',
                "\t\t\t/>",
                "\t\t\t<Tool",
                '\t\t\t\tName="VCLibrarianTool"',
                '\t\t\t\tOutputFile="test.lib"',
                '\t\t\t\tIgnoreAllDefaultLibraries="false"',
                "\t\t\t/>",
                "\t\t\t<Tool",
                '\t\t\t\tName="VCLinkerTool"',
                '\t\t\t\tAdditionalDependencies="a.lib b.lib"',
                '\t\t\t\tAdditionalLibraryDirectories="c;d"',
                '\t\t\t\tOutputFile="test.dll"',
                '\t\t\t\tSubSystem="1"',
                "\t\t\t/>",
                "\t\t</Configuration>",
                '\t\t\tCharacterSet="1"',
            ]
        )

        project_configuration = file_reader._ReadConfiguration("<Configuration")

        expected_values = {
            "additional_dependencies": ["a.lib", "b.lib"],
            "character_set": "",
            "include_directories": ["..\\a", "..\\b"],
            "librarian_ignore_defaults": "false",
            "librarian_output_file": "test.lib",
            "library_directories": ["c", "d"],
            "linker_output_file": "test.dll",
            "managed_extensions": "1",
            "name": "Release",
            "output_type": "2",
            "platform": "Win32",
            "preprocessor_definitions": "WIN32;NDEBUG",
            "sub_system": "1",
            "target_machine": "1",
            "warning_level": "4",
            "whole_program_optimization": "1",
        }
        for name, expected_value in expected_values.items():
            self.assertEqual(
                getattr(project_configuration, name), expected_value, msg=name
            )

    def testReadConfigurationTargetMachine(self):
        """Tests the _ReadConfiguration function and the target machine."""
        test_cases = [
            ("x64", None, "2"),
            ("Itanium", None, ""),
            ("x64", "17", "17"),
        ]
        for platform, target_machine, expected_target_machine in test_cases:
            lines = [f'Name="Release|{platform:s}"']
            if target_machine:
                lines.extend(
                    [
                        "<Tool",
                        'Name="VCLinkerTool"',
                        f'TargetMachine="{target_machine:s}"',
                        "/>",
                    ]
                )
            lines.append("</Configuration>")
            file_reader = self._CreateFileReader(lines)

            project_configuration = file_reader._ReadConfiguration("<Configuration")

            self.assertEqual(
                project_configuration.target_machine, expected_target_machine
            )

    def testReadConfigurations(self):
        """Tests the _ReadConfigurations function."""
        file_reader = self._CreateFileReader(
            [
                "<Platforms>",
                "<Configurations>",
                "<Configuration",
                'Name="Release|Win32"',
                "</Configuration>",
                "<Other>",
                "<Configuration",
                'Name="Release|x64"',
                "</Configuration>",
                "</Configurations>",
                "<Configuration",
                'Name="Other|Win32"',
                "</Configuration>",
            ]
        )
        project_information = resources.VSProjectInformation()

        file_reader._ReadConfigurations(project_information)

        configurations = project_information.configurations
        self.assertEqual(configurations.number_of_configurations, 2)
        self.assertEqual(configurations.names, ["Release"])
        self.assertEqual(configurations.platforms, ["Win32", "x64"])

    def testReadConfigurationsWithoutSection(self):
        """Tests the _ReadConfigurations function without a section."""
        file_reader = self._CreateFileReader(
            ["<Configuration", 'Name="Release|Win32"', "</Configuration>"]
        )
        project_information = resources.VSProjectInformation()

        file_reader._ReadConfigurations(project_information)

        self.assertEqual(project_information.configurations.number_of_configurations, 0)

    def testReadFilesPerFilter(self):
        """Tests the _ReadFiles function with files in different filters."""
        lines = ["<Files>"]
        for filter_name, filename in (
            ("Source Files", "a.c"),
            ("Header Files", "a.h"),
            ("Resource Files", "a.rc"),
            ("Other Files", "a.txt"),
        ):
            lines.extend(
                [
                    "<Filter",
                    f'Name="{filter_name:s}"',
                    ">",
                    "<File",
                    f'RelativePath="{filename:s}"',
                    'RelativePath="unterminated',
                    ">",
                    "</File>",
                    "</Filter>",
                ]
            )
        lines.extend(["</Files>", "<Filter", 'Name="Source Files"'])
        lines.append('RelativePath="b.c"')

        file_reader = self._CreateFileReader(lines)
        project_information = resources.VSProjectInformation()

        file_reader._ReadFiles(project_information)

        self.assertEqual(project_information.source_files, ["a.c"])
        self.assertEqual(project_information.header_files, ["a.h"])
        self.assertEqual(project_information.resource_files, ["a.rc"])

    def testReadProjectInformationValues(self):
        """Tests the values read by the _ReadProjectInformation function."""
        file_reader = self._CreateFileReader(
            [
                'Name="test"',
                'ProjectGUID="{C42F5217-137D-4F10-9D6A-3C6D44E43453}"',
                'RootNamespace="space"',
                'Keyword="Win32Proj"',
                ">",
                'Name="other"',
            ]
        )
        project_information = resources.VSProjectInformation()

        file_reader._ReadProjectInformation(project_information)

        self.assertEqual(project_information.name, "test")
        self.assertEqual(
            project_information.guid, "C42F5217-137D-4F10-9D6A-3C6D44E43453"
        )
        self.assertEqual(project_information.root_name_space, "space")
        self.assertEqual(project_information.keyword, "Win32Proj")

    @test_lib.skipUnlessHasTestFile(["2008.vcproj"])
    def testReadProjectValues(self):
        """Tests the values read by the ReadProject function."""
        file_reader = readers.VS2008ProjectFileReader()
        file_reader.Open(self._GetTestFilePath(["2008.vcproj"]))
        try:
            self.assertTrue(file_reader.ReadHeader())
            project_information = file_reader.ReadProject()
        finally:
            file_reader.Close()

        self.assertEqual(project_information.name, "libcerror")
        self.assertEqual(
            project_information.guid, "C42F5217-137D-4F10-9D6A-3C6D44E43453"
        )
        configurations = project_information.configurations
        self.assertEqual(configurations.names, ["Release", "VSDebug"])
        self.assertEqual(configurations.platforms, ["Win32"])
        self.assertIn(
            "..\\..\\libcerror\\libcerror_error.c", project_information.source_files
        )


# TODO: add tests for VS2010ProjectFileReader
# TODO: add tests for VS2012ProjectFileReader
# TODO: add tests for VS2013ProjectFileReader
# TODO: add tests for VS2015ProjectFileReader
# TODO: add tests for VS2017ProjectFileReader
# TODO: add tests for VS2019ProjectFileReader
# TODO: add tests for VS2022ProjectFileReader
# TODO: add tests for VS2026ProjectFileReader


class VSSolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio solution file reader tests."""

    # pylint: disable=protected-access

    def _CreateFileReader(self, lines):
        """Creates a solution file reader of lines of text.

        Args:
          lines (list[str]): lines of text.

        Returns:
          VS2008SolutionFileReader: solution file reader.
        """
        file_reader = readers.VS2008SolutionFileReader()
        file_reader._file = io.BytesIO("\r\n".join(lines).encode("utf-8"))
        return file_reader

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2012SolutionFileReader()

        result = file_reader._CheckVisualStudioVersion("")
        self.assertFalse(result)

    # TODO: add tests for ReadProjects function.

    def testReadConfigurations(self):
        """Tests the ReadConfigurations function."""
        file_reader = self._CreateFileReader(
            [
                "Global",
                "\tGlobalSection(SolutionConfigurationPlatforms) = preSolution",
                "\t\tRelease|Win32 = Release|Win32",
                "\t\tRelease|x64 = Release|Win32",
                "\t\tOther|x64 = Release|x64",
                "\t\tOther|Win32",
                "\t\tVSDebug|Win32 = VSDebug|Win32",
                "\tEndGlobalSection",
                "\t\tIgnored|Win32 = Ignored|Win32",
                "EndGlobal",
            ]
        )

        solution_configurations = file_reader.ReadConfigurations()

        self.assertEqual(solution_configurations.number_of_configurations, 2)
        self.assertEqual(solution_configurations.names, ["Release", "VSDebug"])
        self.assertEqual(solution_configurations.platforms, ["Win32"])

    def testReadHeader(self):
        """Tests the ReadHeader function."""
        format_line = "Microsoft Visual Studio Solution File, Format Version 10.00"
        test_cases = [
            (["\ufeff", format_line], True),
            (["\ufeff", format_line, "# Visual C++ Express 2008", "Global"], True),
            (["", format_line], False),
            (["\ufeff"], False),
            (["\ufeff", "Bogus"], False),
            (["\ufeff", format_line.replace("10.00", "11.00")], False),
            # The 2008 format does not support VisualStudioVersion.
            (["\ufeff", format_line, "VisualStudioVersion = 12.0.21005.1"], False),
        ]
        for lines, expected_result in test_cases:
            file_reader = self._CreateFileReader(lines)

            self.assertEqual(file_reader.ReadHeader(), expected_result, msg=lines)

    def testReadHeaderWithVisualStudioVersion(self):
        """Tests the ReadHeader function with a supported VisualStudioVersion."""
        file_reader = readers.VS2013SolutionFileReader()
        file_reader._file = io.BytesIO(
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"VisualStudioVersion = 12.0.21005.1\r\n"
            b"Global\r\n"
        )

        self.assertTrue(file_reader.ReadHeader())
        self.assertEqual(file_reader._ReadLine(), "Global")

    def testReadProject(self):
        """Tests the ReadProject function."""
        prefix = 'Project("{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}") = '
        file_reader = self._CreateFileReader(
            [
                f'{prefix:s}"test", "test\\test.vcproj", "{{A-B-C-D-E}}"',
                "\tProjectSection(ProjectDependencies) = postProject",
                "\t\t{1-2-3-4-5} = {1-2-3-4-5}",
                "\t\t{1-2-3-4-6} = {1-2-3-4-7}",
                "\t\tmalformed",
                "\tEndProjectSection",
                "\t\t{1-2-3-4-8} = {1-2-3-4-8}",
                "EndProject",
            ]
        )

        solution_project = file_reader.ReadProject()

        self.assertEqual(solution_project.name, "test")
        self.assertEqual(solution_project.filename, "test\\test")
        self.assertEqual(solution_project.guid, "a-b-c-d-e")
        self.assertEqual(solution_project.dependencies, ["1-2-3-4-5"])
        self.assertIsNone(file_reader.ReadProject())

    def testReadProjectWithUnsupportedLine(self):
        """Tests the ReadProject function with an unsupported project line."""
        file_reader = self._CreateFileReader(
            [
                'Project("{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}") = "test", '
                '"test\\test.vcxproj", "{A-B-C-D-E}"',
                "EndProject",
            ]
        )

        self.assertIsNone(file_reader.ReadProject())


class VS2008SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2008 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckFormatVersion(self):
        """Tests the _CheckFormatVersion function."""
        file_reader = readers.VS2008SolutionFileReader()

        line = "Microsoft Visual Studio Solution File, Format Version 10.00"
        result = file_reader._CheckFormatVersion(line)
        self.assertTrue(result)

        line = "Microsoft Visual Studio Solution File, Format Version BOGUS"
        result = file_reader._CheckFormatVersion(line)
        self.assertFalse(result)

    @test_lib.skipUnlessHasTestFile(["2008.sln"])
    def testReadHeader(self):
        """Tests the ReadHeader function."""
        file_reader = readers.VS2008SolutionFileReader()

        path = self._GetTestFilePath(["2008.sln"])
        file_reader.Open(path)

        result = file_reader.ReadHeader()
        self.assertTrue(result)

        file_reader.Close()

    @test_lib.skipUnlessHasTestFile(["2008.sln"])
    def testReadProjects(self):
        """Tests the ReadProjects function."""
        file_reader = readers.VS2008SolutionFileReader()

        path = self._GetTestFilePath(["2008.sln"])
        file_reader.Open(path)

        file_reader.ReadHeader()

        solution_projects = file_reader.ReadProjects()
        self.assertEqual(len(solution_projects), 3)

        file_reader.Close()


class VS2010SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2010 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckFormatVersion(self):
        """Tests the _CheckFormatVersion function."""
        file_reader = readers.VS2010SolutionFileReader()

        line = "Microsoft Visual Studio Solution File, Format Version 11.00"
        result = file_reader._CheckFormatVersion(line)
        self.assertTrue(result)

        line = "Microsoft Visual Studio Solution File, Format Version BOGUS"
        result = file_reader._CheckFormatVersion(line)
        self.assertFalse(result)


class VS2012SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2012 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckFormatVersion(self):
        """Tests the _CheckFormatVersion function."""
        file_reader = readers.VS2012SolutionFileReader()

        line = "Microsoft Visual Studio Solution File, Format Version 12.00"
        result = file_reader._CheckFormatVersion(line)
        self.assertTrue(result)

        line = "Microsoft Visual Studio Solution File, Format Version BOGUS"
        result = file_reader._CheckFormatVersion(line)
        self.assertFalse(result)


class VS2013SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2013 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2013SolutionFileReader()

        line = "VisualStudioVersion = 12.0.21005.10"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertTrue(result)

        line = "VisualStudioVersion = BOGUS"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertFalse(result)


class VS2015SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2015 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2015SolutionFileReader()

        line = "VisualStudioVersion = 14.0.25420.1"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertTrue(result)

        line = "VisualStudioVersion = BOGUS"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertFalse(result)


class VS2017SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2017 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2017SolutionFileReader()

        line = "VisualStudioVersion = 15.0.26730.10"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertTrue(result)

        line = "VisualStudioVersion = BOGUS"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertFalse(result)


class VS2019SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2019 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2019SolutionFileReader()

        line = "VisualStudioVersion = 16.0.33423.256"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertTrue(result)

        line = "VisualStudioVersion = BOGUS"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertFalse(result)


class VS2022SolutionFileReaderTest(test_lib.BaseTestCase):
    """Visual Studio 2022 solution file reader tests."""

    # pylint: disable=protected-access

    def testCheckVisualStudioVersion(self):
        """Tests the _CheckVisualStudioVersion function."""
        file_reader = readers.VS2022SolutionFileReader()

        line = "VisualStudioVersion = 17.5.33516.290"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertTrue(result)

        line = "VisualStudioVersion = BOGUS"
        result = file_reader._CheckVisualStudioVersion(line)
        self.assertFalse(result)


# TODO: add tests for VS2026SolutionFileReaderTest


if __name__ == "__main__":
    unittest.main()
