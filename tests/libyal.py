"""Tests for the libyal sources classes."""

import os
import re
import unittest
import uuid
import warnings

from vstools import libyal
from vstools import resources

from tests import test_lib


class Bzip2VSProjectInformationTest(test_lib.BaseTestCase):
    """Bzip2 Visual Studio project information tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        project_information = libyal.Bzip2VSProjectInformation()

        self.assertIn("..\\..\\..\\bzip2\\compress.c", project_information.source_files)

        self.assertIn("..\\..\\..\\bzip2\\bzlib.h", project_information.header_files)


class ZlibVSProjectInformationTest(test_lib.BaseTestCase):
    """Zlib Visual Studio project information tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        project_information = libyal.ZlibVSProjectInformation()

        self.assertIn("..\\..\\..\\zlib\\adler32.c", project_information.source_files)

        self.assertIn("..\\..\\..\\zlib\\zlib.h", project_information.header_files)

        self.assertIn(
            "..\\..\\..\\zlib\\win32\\zlib1.rc", project_information.resource_files
        )


class ReleaseVSProjectConfigurationTest(test_lib.BaseTestCase):
    """Release VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleaseVSProjectConfiguration()

        self.assertEqual(configuration.name, "Release")
        self.assertEqual(configuration.platform, "Win32")
        self.assertEqual(configuration.character_set, "1")
        self.assertEqual(configuration.runtime_library, "2")
        self.assertEqual(configuration.warning_level, "4")
        self.assertEqual(configuration.compile_as, "1")
        self.assertEqual(configuration.target_machine, "1")


class ReleaseDllVSProjectConfiguration(test_lib.BaseTestCase):
    """Release DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleaseDllVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "2")
        self.assertEqual(
            configuration.linker_output_file, "$(OutDir)\\$(ProjectName).dll"
        )
        self.assertEqual(configuration.library_directories, "")
        self.assertEqual(configuration.randomized_base_address, "2")
        self.assertEqual(configuration.data_execution_prevention, "2")
        self.assertEqual(configuration.import_library, "$(OutDir)\\$(ProjectName).lib")
        self.assertTrue(configuration.linker_values_set)


class ReleaseDotNetDllVSProjectConfiguration(test_lib.BaseTestCase):
    """Release .Net DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleaseDotNetDllVSProjectConfiguration()

        self.assertEqual(configuration.compile_as, "2")
        self.assertEqual(configuration.managed_extensions, "1")


class ReleaseExeVSProjectConfiguration(test_lib.BaseTestCase):
    """Release EXE VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleaseExeVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "1")
        self.assertEqual(configuration.whole_program_optimization, "1")
        self.assertEqual(configuration.link_incremental, "1")
        self.assertEqual(configuration.sub_system, "1")
        self.assertEqual(configuration.optimize_references, "2")
        self.assertEqual(configuration.enable_comdat_folding, "2")
        self.assertEqual(configuration.randomized_base_address, "2")
        self.assertEqual(configuration.data_execution_prevention, "2")
        self.assertEqual(configuration.target_machine, "1")
        self.assertTrue(configuration.linker_values_set)


class ReleaseLibraryVSProjectConfiguration(test_lib.BaseTestCase):
    """Release library VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleaseLibraryVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "4")
        self.assertEqual(
            configuration.librarian_output_file, "$(OutDir)\\$(ProjectName).lib"
        )
        self.assertEqual(configuration.librarian_ignore_defaults, "false")


class ReleasePythonDllVSProjectConfiguration(test_lib.BaseTestCase):
    """Release Python DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.ReleasePythonDllVSProjectConfiguration()

        self.assertEqual(
            configuration.linker_output_file, "$(OutDir)\\$(ProjectName).pyd"
        )
        self.assertEqual(configuration.library_directories, ["C:\\Python27\\libs"])


class VSDebugVSProjectConfigurationTest(test_lib.BaseTestCase):
    """VSDebug VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugVSProjectConfiguration()

        self.assertEqual(configuration.name, "VSDebug")
        self.assertEqual(configuration.platform, "Win32")
        self.assertEqual(configuration.character_set, "1")
        self.assertEqual(configuration.optimization, "0")
        self.assertEqual(configuration.basic_runtime_checks, "3")
        self.assertEqual(configuration.smaller_type_check, "true")
        self.assertEqual(configuration.runtime_library, "3")
        self.assertEqual(configuration.warning_level, "4")
        self.assertEqual(configuration.debug_information_format, "3")
        self.assertEqual(configuration.compile_as, "1")
        self.assertEqual(configuration.target_machine, "1")


class VSDebugDllVSProjectConfiguration(test_lib.BaseTestCase):
    """VSDebug DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugDllVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "2")
        self.assertEqual(
            configuration.linker_output_file, "$(OutDir)\\$(ProjectName).dll"
        )
        self.assertEqual(configuration.library_directories, "")
        self.assertEqual(configuration.generate_debug_information, "true")
        self.assertEqual(configuration.randomized_base_address, "1")
        self.assertEqual(configuration.data_execution_prevention, "1")
        self.assertEqual(configuration.import_library, "$(OutDir)\\$(ProjectName).lib")
        self.assertTrue(configuration.linker_values_set)


class VSDebugDotNetDllVSProjectConfiguration(test_lib.BaseTestCase):
    """VSDebug .Net DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugDotNetDllVSProjectConfiguration()

        self.assertEqual(configuration.compile_as, "2")
        self.assertEqual(configuration.managed_extensions, "1")
        self.assertEqual(configuration.basic_runtime_checks, "")
        self.assertEqual(configuration.smaller_type_check, "")


class VSDebugExeVSProjectConfiguration(test_lib.BaseTestCase):
    """VSDebug EXE VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugExeVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "1")
        self.assertEqual(configuration.generate_debug_information, "true")
        self.assertEqual(configuration.link_incremental, "1")
        self.assertEqual(configuration.sub_system, "1")
        self.assertEqual(configuration.optimize_references, "2")
        self.assertEqual(configuration.enable_comdat_folding, "2")
        self.assertEqual(configuration.randomized_base_address, "1")
        self.assertEqual(configuration.data_execution_prevention, "1")
        self.assertEqual(configuration.target_machine, "1")
        self.assertTrue(configuration.linker_values_set)


class VSDebugLibraryVSProjectConfiguration(test_lib.BaseTestCase):
    """VSDebug library VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugLibraryVSProjectConfiguration()

        self.assertEqual(configuration.output_type, "4")
        self.assertEqual(
            configuration.librarian_output_file, "$(OutDir)\\$(ProjectName).lib"
        )
        self.assertEqual(configuration.librarian_ignore_defaults, "false")


class VSDebugPythonDllVSProjectConfiguration(test_lib.BaseTestCase):
    """VSDebug Python DLL VS project configuration tests."""

    def testInitialize(self):
        """Tests the __init__ function."""
        configuration = libyal.VSDebugPythonDllVSProjectConfiguration()

        self.assertEqual(
            configuration.linker_output_file, "$(OutDir)\\$(ProjectName).pyd"
        )
        self.assertEqual(configuration.library_directories, ["C:\\Python27\\libs"])


class LibyalSourceVSSolutionTest(test_lib.BaseTestCase):
    """Libyal source Visual Studio solution generator tests."""

    # pylint: disable=protected-access

    def _ConvertSourceDirectory(self, output_version, **keyword_arguments):
        """Converts a source directory.

        Args:
          output_version (str): output Visual Studio version.
          keyword_arguments (dict[str, object]): arguments of the solution.

        Returns:
          dict[str, str]: content of the output files per relative path.
        """
        solution = libyal.LibyalSourceVSSolution(**keyword_arguments)

        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateSourceDirectory(temp_directory)

            with test_lib.ChangeDirectory(temp_directory):
                self.assertTrue(solution.Convert(temp_directory, output_version))
                return test_lib.ReadTextFiles(f"vs{output_version:s}")

    def _ReadMakefileOfProject(
        self, project_name, lines, directory_name=None, **keyword_arguments
    ):
        """Reads a Makefile.am of a project of the "libtest" solution.

        Args:
          project_name (str): name of the project.
          lines (list[str]): lines of the Makefile.am.
          directory_name (Optional[str]): name of the directory of the
              Makefile.am, where None represents the project name.
          keyword_arguments (dict[str, object]): arguments of the solution.

        Returns:
          tuple[VSProjectInformation, VSProjectConfiguration,
              VSProjectConfiguration]: project information, release and debug
              project configuration.
        """
        solution = libyal.LibyalSourceVSSolution(**keyword_arguments)

        project_information = resources.VSProjectInformation()
        project_information.name = project_name
        release_project_configuration = libyal.ReleaseVSProjectConfiguration()
        debug_project_configuration = libyal.VSDebugVSProjectConfiguration()

        directory_name = directory_name or project_name
        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateFiles(
                temp_directory, {f"{directory_name:s}/Makefile.am": lines}
            )
            # Local dependencies are detected in the current directory.
            os.mkdir(os.path.join(temp_directory, "libuna"))

            with test_lib.ChangeDirectory(temp_directory):
                solution._ReadMakefile(
                    os.path.join(temp_directory, directory_name, "Makefile.am"),
                    "libtest",
                    project_information,
                    release_project_configuration,
                    debug_project_configuration,
                )

        return (
            project_information,
            release_project_configuration,
            debug_project_configuration,
        )

    def testConfigureAsBzip2Dll(self):
        """Tests the _ConfigureAsBzip2Dll function."""
        solution = libyal.LibyalSourceVSSolution()

        project_information = resources.VSProjectInformation()
        release_project_configuration = libyal.ReleaseVSProjectConfiguration()
        debug_project_configuration = libyal.VSDebugVSProjectConfiguration()

        solution._ConfigureAsBzip2Dll(
            project_information,
            release_project_configuration,
            debug_project_configuration,
        )
        self.assertIn(
            "..\\..\\..\\bzip2", release_project_configuration.include_directories
        )
        self.assertTrue(
            release_project_configuration.preprocessor_definitions.endswith(";BZ_DLL")
        )
        self.assertIn(
            "..\\..\\..\\bzip2", debug_project_configuration.include_directories
        )
        self.assertTrue(
            debug_project_configuration.preprocessor_definitions.endswith(";BZ_DLL")
        )

    def testConfigureAsZlibDll(self):
        """Tests the _ConfigureAsZlibDll function."""
        solution = libyal.LibyalSourceVSSolution()

        project_information = resources.VSProjectInformation()
        release_project_configuration = libyal.ReleaseVSProjectConfiguration()
        debug_project_configuration = libyal.VSDebugVSProjectConfiguration()

        solution._ConfigureAsZlibDll(
            project_information,
            release_project_configuration,
            debug_project_configuration,
        )
        self.assertIn(
            "..\\..\\..\\zlib", release_project_configuration.include_directories
        )
        self.assertTrue(
            release_project_configuration.preprocessor_definitions.endswith(";ZLIB_DLL")
        )
        self.assertIn(
            "..\\..\\..\\zlib", debug_project_configuration.include_directories
        )
        self.assertTrue(
            debug_project_configuration.preprocessor_definitions.endswith(";ZLIB_DLL")
        )

    def testConfigureLibuuid(self):
        """Tests the _ConfigureLibuuid function."""
        solution = libyal.LibyalSourceVSSolution()

        project_information = resources.VSProjectInformation()
        release_project_configuration = libyal.ReleaseVSProjectConfiguration()
        debug_project_configuration = libyal.VSDebugVSProjectConfiguration()

        solution._ConfigureLibuuid(
            project_information,
            release_project_configuration,
            debug_project_configuration,
        )
        self.assertIn(
            "rpcrt4.lib", release_project_configuration.additional_dependencies
        )
        self.assertIn("rpcrt4.lib", debug_project_configuration.additional_dependencies)

    def testConfigureLibuuidTwice(self):
        """Tests that _ConfigureLibuuid adds the dependency only once."""
        solution = libyal.LibyalSourceVSSolution()

        release_project_configuration = libyal.ReleaseVSProjectConfiguration()
        debug_project_configuration = libyal.VSDebugVSProjectConfiguration()

        for _ in range(2):
            solution._ConfigureLibuuid(
                resources.VSProjectInformation(),
                release_project_configuration,
                debug_project_configuration,
            )

        self.assertEqual(
            release_project_configuration.additional_dependencies, ["rpcrt4.lib"]
        )
        self.assertEqual(
            debug_project_configuration.additional_dependencies, ["rpcrt4.lib"]
        )

    def testCreateThirdPartyDependencies(self):
        """Tests the _CreateThirdPartyDependencies function."""
        solution = libyal.LibyalSourceVSSolution()

        first_project = resources.VSProjectInformation()
        first_project.third_party_dependencies = ["bzip2", "zlib"]
        second_project = resources.VSProjectInformation()
        second_project.third_party_dependencies = ["zlib", "bogus"]

        solution_projects = []
        projects_by_guid = {"1": first_project, "2": second_project}

        with self.assertLogs(level="WARNING") as log_context:
            solution._CreateThirdPartyDependencies(
                solution_projects, projects_by_guid, {"zlib.dll": "abcd"}
            )

        self.assertEqual(
            log_context.output,
            ["WARNING:root:Unsupported third party dependency: bogus"],
        )
        self.assertEqual(
            [(project.name, project.filename) for project in solution_projects],
            [("bzip2", "bzip2\\bzip2"), ("zlib", "zlib\\zlib")],
        )
        bzip2_guid = solution_projects[0].guid
        self.assertEqual(str(uuid.UUID(bzip2_guid)), bzip2_guid)
        self.assertEqual(solution_projects[1].guid, "abcd")
        self.assertEqual(len(projects_by_guid), 4)

        for name, guid, source_file, preprocessor_definition in (
            ("bzip2", bzip2_guid, "..\\..\\..\\bzip2\\bzlib.c", "BZ_DLL"),
            ("zlib", "abcd", "..\\..\\..\\zlib\\zutil.c", "ZLIB_DLL"),
        ):
            project_information = projects_by_guid[guid]
            self.assertEqual(project_information.name, name)
            self.assertEqual(project_information.guid, guid)
            self.assertEqual(project_information.root_name_space, name)
            self.assertIn(source_file, project_information.source_files)

            configurations = project_information.configurations
            self.assertEqual(configurations.names, ["Release", "VSDebug"])

            for project_configuration in configurations.GetSorted():
                self.assertEqual(project_configuration.output_type, "2")
                self.assertTrue(
                    project_configuration.preprocessor_definitions.endswith(
                        f";{preprocessor_definition:s}"
                    )
                )

    def testCreateThirdPartyDependenciesWithExistingIdentifier(self):
        """Tests that _CreateThirdPartyDependencies prefers the name over .dll."""
        solution = libyal.LibyalSourceVSSolution()

        project_information = resources.VSProjectInformation()
        project_information.third_party_dependencies = ["zlib"]
        solution_projects = []

        solution._CreateThirdPartyDependencies(
            solution_projects,
            {"1": project_information},
            {"zlib": "abcd", "zlib.dll": "ef01"},
        )

        self.assertEqual([project.guid for project in solution_projects], ["abcd"])

    def testReadMakefileOfLibrary(self):
        """Tests the _ReadMakefile function on a library."""
        lines = [
            "AM_CPPFLAGS = \\",
            "\t-I../include \\",
            "\t@LIBUNA_CPPFLAGS@ \\",
            "\t@LIBMISSING_CPPFLAGS@ \\",
            "\t@BZIP2_CPPFLAGS@ \\",
            "\t@ZLIB_CPPFLAGS@\\",
            # Without a mount tool suffix libfuse is ignored.
            "\t@LIBFUSE_CPPFLAGS@",
            "",
            "@IGNORED_CPPFLAGS@",
            "libtest_la_SOURCES = \\",
            "\tb.c a.cpp \\",
            "\ttest.h test.y\\",
            "\tc.c",
            "",
            "ignored.c",
            "libtest_la_LIBADD = \\",
            "\t@LIBUNA_LIBADD@ \\",
            "\t../libfoo/libfoo.la \\",
            "\t@LIBUUID_LIBADD@ \\",
            "\t@LIBCRYPTO_LIBADD@ \\",
            "\t@LIBDL_LIBADD@ \\",
            "\t@LIBINTL@ \\",
            "\t@PTHREAD_LIBADD@ \\",
            "\tbogus \\",
            "\tendif",
            "",
            "@IGNORED_LIBADD@",
            "EXTRA_DIST = \\",
            "\td.c e.h \\",
            "\tf.rc g.txt\\",
            "\th.cpp",
            "",
            "ignored.c",
        ]
        with self.assertLogs(level="WARNING") as log_context:
            project_information, release_configuration, debug_configuration = (
                self._ReadMakefileOfProject("libtest", lines)
            )

        self.assertEqual(len(log_context.output), 4)
        self.assertIn("missing space before \\ in line: ", log_context.output[0])
        self.assertIn("missing space before \\ in line: ", log_context.output[1])
        self.assertIn("dependency definition: bogus", log_context.output[2])
        self.assertIn("Space missing before '\\' in line: ", log_context.output[3])

        prefix = "..\\..\\libtest\\"
        self.assertEqual(
            project_information.source_files,
            [f"{prefix:s}{name:s}" for name in ("a.cpp", "b.c", "c.c", "d.c", "h.cpp")],
        )
        self.assertEqual(
            project_information.header_files,
            [f"{prefix:s}e.h", f"{prefix:s}test.h"],
        )
        self.assertEqual(project_information.resource_files, [f"{prefix:s}f.rc"])
        self.assertEqual(project_information.dependencies, ["libuna", "libfoo"])
        self.assertEqual(project_information.third_party_dependencies, [])

        expected_include_directories = [
            "..\\..\\include",
            "..\\..\\common",
            "..\\..\\libuna",
            "..\\..\\..\\bzip2",
            "..\\..\\..\\zlib",
        ]
        expected_preprocessor_definitions = (
            "_CRT_SECURE_NO_DEPRECATE;HAVE_LOCAL_LIBUNA;BZ_DLL;ZLIB_DLL;"
            "LIBTEST_DLL_EXPORT"
        )
        for project_configuration in (release_configuration, debug_configuration):
            self.assertEqual(
                project_configuration.include_directories, expected_include_directories
            )
            self.assertEqual(
                project_configuration.preprocessor_definitions,
                expected_preprocessor_definitions,
            )
            self.assertEqual(
                project_configuration.additional_dependencies, ["rpcrt4.lib"]
            )

    def testReadMakefileOfProgram(self):
        """Tests the _ReadMakefile function on a program."""
        lines = [
            "testinfo_SOURCES = \\",
            "\tinfo.c info.h \\",
            "\t../libtest/shared.c notes.txt",
            "",
            "ignored.c",
            "testinfo_LDADD = \\",
            "\t@LIBUNA_LIBADD@ \\",
            "\t../libfoo/libfoo.la \\",
            "\t@LIBFUSE_LIBADD@ \\",
            "\t@LIBCRYPTO_LIBADD@ \\",
            "\t@LIBUUID_LIBADD@ \\",
            "\t@PTHREAD_LIBADD@ \\",
            "\tbogus",
            "",
            "@IGNORED_LIBADD@",
        ]
        with self.assertLogs(level="WARNING") as log_context:
            project_information, release_configuration, _ = self._ReadMakefileOfProject(
                "testinfo", lines, directory_name="testtools"
            )

        self.assertEqual(
            log_context.output,
            ["WARNING:root:Unuspported dependency definition: bogus"],
        )
        self.assertEqual(
            project_information.source_files,
            ["..\\..\\libtest\\shared.c", "..\\..\\testtools\\info.c"],
        )
        self.assertEqual(
            project_information.header_files, ["..\\..\\testtools\\info.h"]
        )
        self.assertEqual(project_information.dependencies, ["libuna", "libfoo"])
        self.assertEqual(
            release_configuration.preprocessor_definitions,
            "WIN32;NDEBUG;_CONSOLE;_CRT_SECURE_NO_DEPRECATE;LIBTEST_DLL_IMPORT",
        )
        self.assertEqual(release_configuration.additional_dependencies, ["rpcrt4.lib"])

    def testReadMakefileWithThirdPartyDependencies(self):
        """Tests the _ReadMakefile function with third party dependencies."""
        lines = ["AM_CFLAGS = \\", "\t@BZIP2_CPPFLAGS@ \\", "\t@ZLIB_CPPFLAGS@"]

        project_information, _, _ = self._ReadMakefileOfProject("libfoo", lines)

        self.assertEqual(project_information.dependencies, ["bzip2", "zlib"])
        self.assertEqual(
            project_information.third_party_dependencies, ["bzip2", "zlib"]
        )

    def testReadMakefileOfOtherProjects(self):
        """Tests the preprocessor definitions of the other types of projects."""
        project_information, release_configuration, _ = self._ReadMakefileOfProject(
            "libfoo", []
        )
        self.assertEqual(project_information.dependencies, [])
        self.assertEqual(
            release_configuration.preprocessor_definitions,
            "_CRT_SECURE_NO_DEPRECATE;HAVE_LOCAL_LIBFOO",
        )

        _, release_configuration, _ = self._ReadMakefileOfProject(
            "pytest", [], python_path="C:\\NewPython"
        )
        self.assertEqual(
            release_configuration.preprocessor_definitions,
            "_CRT_SECURE_NO_DEPRECATE;HAVE_PYCONFIG_H;LIBTEST_DLL_IMPORT",
        )
        self.assertEqual(
            release_configuration.include_directories[-1], "C:\\NewPython\\include"
        )

        project_information, release_configuration, debug_configuration = (
            self._ReadMakefileOfProject("test.net", [])
        )
        self.assertEqual(project_information.dependencies, ["libtest"])
        self.assertEqual(
            release_configuration.preprocessor_definitions,
            "_CRT_SECURE_NO_DEPRECATE;LIBTEST_DLL_IMPORT",
        )
        self.assertEqual(release_configuration.additional_dependencies, ["libtest.lib"])
        self.assertEqual(debug_configuration.additional_dependencies, ["libtest.lib"])

    def testReadMakefileOfMountTool(self):
        """Tests the _ReadMakefile function on a mount tool."""
        lines = ["AM_CPPFLAGS = \\", "\t@LIBFUSE_CPPFLAGS@"]

        _, release_configuration, debug_configuration = self._ReadMakefileOfProject(
            "testmount", lines
        )

        self.assertEqual(
            release_configuration.include_directories[2:], ["..\\..\\..\\dokan\\dokan"]
        )
        self.assertIn(";HAVE_LIBDOKAN;", release_configuration.preprocessor_definitions)
        for project_configuration in (release_configuration, debug_configuration):
            self.assertEqual(
                project_configuration.additional_dependencies,
                ["..\\..\\..\\dokan\\msvscpp\\$(ConfigurationName)\\dokan.lib"],
            )

    def testReadMakefileOfMountToolWithDokany(self):
        """Tests the _ReadMakefile function on a mount tool with DokanY."""
        lines = ["AM_CPPFLAGS = \\", "\t@LIBFUSE_CPPFLAGS@"]

        _, release_configuration, debug_configuration = self._ReadMakefileOfProject(
            "testmount", lines, with_dokany=True
        )

        self.assertEqual(
            release_configuration.include_directories[2:],
            ["..\\..\\..\\dokany\\dokan", "..\\..\\..\\dokany\\sys"],
        )
        for project_configuration, directory_name in (
            (release_configuration, "Release"),
            (debug_configuration, "Debug"),
        ):
            self.assertEqual(len(project_configuration.additional_dependencies), 1)
            dependency = project_configuration.additional_dependencies[0]
            self.assertTrue(dependency.startswith("..\\..\\..\\dokany\\dokan\\"))
            self.assertTrue(
                dependency.endswith(f"\\$(Platform)\\{directory_name:s}\\dokan1.lib")
            )

    def testReadMakefilePrograms(self):
        """Tests the _ReadMakefilePrograms function."""
        solution = libyal.LibyalSourceVSSolution()
        lines = [
            "AM_CPPFLAGS = \\",
            "\t-I../include",
            "",
            "bin_PROGRAMS = \\",
            "\ttestexport \\",
            "\ttestinfo",
            "",
            "ignored",
            "check_PROGRAMS = \\",
            "\ttest_error",
        ]
        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateFiles(temp_directory, {"Makefile.am": lines})

            bin_programs = solution._ReadMakefilePrograms(
                os.path.join(temp_directory, "Makefile.am")
            )

        self.assertEqual(bin_programs, ["testexport", "testinfo", "test_error"])

    def testConvert(self):
        """Tests the Convert function."""
        with self.assertLogs(level="WARNING") as log_context:
            output_files = self._ConvertSourceDirectory("2010")

        messages = sorted(log_context.output)
        self.assertEqual(len(messages), 2)
        self.assertEqual(
            messages[0], "WARNING:root:Missing GUID for dependency: libfoo"
        )
        self.assertIn("No such file: ", messages[1])
        self.assertIn("libempty", messages[1])

        project_names = [
            "libtest",
            "libuna",
            "pytest",
            "test.net",
            "test_error",
            "testinfo",
            "testmount",
            "zlib",
        ]
        expected_paths = [f"{name:s}/{name:s}.vcxproj" for name in project_names]
        expected_paths.extend(["Makefile.am", "libtest.sln"])
        self.assertEqual(sorted(output_files), sorted(expected_paths))

        makefile_am_paths = [
            os.path.join(name, f"{name:s}.vcxproj") for name in project_names
        ]
        expected_makefile_am = "\n".join(
            ["MSVSCPP_FILES = \\"]
            + [f"\t{path:s} \\" for path in sorted(makefile_am_paths)]
            + [
                "\tlibtest.sln",
                "",
                "EXTRA_DIST = \\",
                "\t$(MSVSCPP_FILES)",
                "",
                "DISTCLEANFILES = \\",
                "\tMakefile \\",
                "\tMakefile.in",
                "",
                "",
            ]
        )
        self.assertEqual(output_files["Makefile.am"], expected_makefile_am)

        solution_data = output_files["libtest.sln"]
        self.assertIn("Release|x64 = Release|x64", solution_data)
        self.assertIn("VSDebug|Win32 = VSDebug|Win32", solution_data)

        # The identifiers of the existing solution are reused.
        self.assertIn(
            "<ProjectGuid>{11111111-0000-0000-0000-000000000001}</ProjectGuid>",
            output_files["libtest/libtest.vcxproj"],
        )
        self.assertIn(
            "<ProjectGuid>{11111111-0000-0000-0000-000000000002}</ProjectGuid>",
            output_files["libuna/libuna.vcxproj"],
        )

        expected_values = {
            "libtest": ("DynamicLibrary", "LIBTEST_DLL_EXPORT", "$(OutDir)"),
            "libuna": ("StaticLibrary", "HAVE_LOCAL_LIBUNA", "<Lib>"),
            "pytest": ("DynamicLibrary", "HAVE_PYCONFIG_H", ".pyd</OutputFile>"),
            "test.net": ("DynamicLibrary", "<CLRSupport>true", "libtest.lib;"),
            "test_error": ("Application", "LIBTEST_DLL_IMPORT", "Console"),
            "testinfo": ("Application", "_CONSOLE", "Console"),
            "testmount": ("Application", "_CONSOLE", "Console"),
            "zlib": ("DynamicLibrary", "ZLIB_DLL", "zlib1.rc"),
        }
        for name, (output_type, first_value, second_value) in expected_values.items():
            data = output_files[f"{name:s}/{name:s}.vcxproj"]
            self.assertIn(
                f"<ConfigurationType>{output_type:s}</ConfigurationType>", data
            )
            self.assertIn(first_value, data, msg=name)
            self.assertIn(second_value, data, msg=name)

        self.assertIn(
            '<ProjectReference Include="..\\libuna\\libuna.vcxproj">',
            output_files["libtest/libtest.vcxproj"],
        )

    def testConvertTo2008WithoutPythonDll(self):
        """Tests the Convert function to 2008 without a Python module DLL."""
        with self.assertLogs(level="WARNING"):
            output_files = self._ConvertSourceDirectory(
                "2008", generate_python_dll=False
            )

        self.assertIn("libtest/libtest.vcproj", output_files)
        self.assertNotIn("pytest/pytest.vcproj", output_files)
        project_path = os.path.join("libtest", "libtest.vcproj")
        self.assertIn(f"\t{project_path:s}", output_files["Makefile.am"])
        self.assertNotIn("x64", output_files["libtest.sln"])

    def testConvertWithoutExistingSolution(self):
        """Tests the Convert function without an existing solution."""
        solution = libyal.LibyalSourceVSSolution()

        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateFiles(
                temp_directory,
                {
                    "configure.ac": ["AC_INIT(", " [libtest],"],
                    "libtest/Makefile.am": [],
                },
            )
            with test_lib.ChangeDirectory(temp_directory):
                self.assertTrue(solution.Convert(temp_directory, "2010"))

                data = test_lib.ReadTextFile(os.path.join("vs2010", "libtest.sln"))

        match = re.search(r'"libtest\\libtest\.vcxproj", "\{([^}]*)\}"', data)
        self.assertIsNotNone(match)
        self.assertEqual(str(uuid.UUID(match.group(1))).upper(), match.group(1))

    def testConvertWithUnsupportedSourceDirectory(self):
        """Tests the Convert function with unsupported source directories."""
        solution = libyal.LibyalSourceVSSolution()

        test_cases = [
            ({}, "No such file: "),
            ({"configure.ac": ["AC_PREREQ(2.71)"]}, "determine solution name"),
            ({"configure.ac": ["AC_INIT(", " libtest,"]}, "determine solution name"),
            (
                {
                    "configure.ac": ["AC_INIT(", " [libtest],"],
                    "msvscpp/libtest.sln": ["bogus"],
                },
                "Unable to read solution file: ",
            ),
        ]
        for files, expected_message in test_cases:
            with test_lib.TempDirectory() as temp_directory:
                test_lib.CreateFiles(temp_directory, files)

                with test_lib.ChangeDirectory(temp_directory):
                    with self.assertLogs(level="WARNING") as log_context:
                        # The function does not close the solution file on
                        # error, which can emit a ResourceWarning.
                        with warnings.catch_warnings():
                            warnings.simplefilter("ignore", ResourceWarning)
                            result = solution.Convert(temp_directory, "2010")

                    self.assertFalse(os.path.exists("vs2010"))

            self.assertFalse(result)
            self.assertEqual(len(log_context.output), 1)
            self.assertIn(expected_message, log_context.output[0])


if __name__ == "__main__":
    unittest.main()
