"""Tests for the script to generate Visual Studio (express) files."""

import contextlib
import io
import logging
import os
import runpy
import sys
import unittest

from vstools import resources
from vstools.scripts import msvscpp_convert

from tests import test_lib


class MsvscppConvertTest(test_lib.BaseTestCase):
    """Tests for the script to generate Visual Studio (express) files."""

    def setUp(self):
        """Makes preparations before running an individual test."""
        self._arguments = sys.argv
        self._log_handlers = list(logging.root.handlers)
        self._log_level = logging.root.level

    def tearDown(self):
        """Cleans up after running an individual test."""
        sys.argv = self._arguments
        logging.root.handlers = self._log_handlers
        logging.root.setLevel(self._log_level)

    def _RunMain(self, arguments):
        """Runs the Main function.

        Args:
          arguments (list[str]): command line arguments.

        Returns:
          tuple[int, str]: exit code and output.
        """
        sys.argv = ["msvscpp-convert.py"] + arguments

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with contextlib.redirect_stderr(io.StringIO()):
                exit_code = msvscpp_convert.Main()

        return exit_code, output.getvalue()

    def _RunMainOnSourceDirectory(self, arguments, output_version):
        """Runs the Main function on a source directory.

        Args:
          arguments (list[str]): command line arguments.
          output_version (str): expected output Visual Studio version.

        Returns:
          dict[str, str]: content of the project files per project name.
        """
        project_files = {}
        with test_lib.TempDirectory() as temp_directory:
            test_lib.CreateSourceDirectory(temp_directory)
            test_lib.CreateFiles(
                temp_directory,
                {
                    "testtools/Makefile.am": [
                        "bin_PROGRAMS = \\",
                        "\ttestmount",
                        "",
                        "AM_CPPFLAGS = \\",
                        "\t@LIBFUSE_CPPFLAGS@",
                    ]
                },
            )
            with test_lib.ChangeDirectory(temp_directory):
                # The source directory has a dependency without a project and a
                # library without a Makefile.am.
                with self.assertLogs(level="WARNING"):
                    exit_code, output = self._RunMain(arguments + [temp_directory])

                output_directory = f"vs{output_version:s}"
                extension = "vcproj" if output_version == "2008" else "vcxproj"
                for name in os.listdir(output_directory):
                    path = os.path.join(
                        output_directory, name, f"{name:s}.{extension:s}"
                    )
                    if os.path.isfile(path):
                        project_files[name] = test_lib.ReadTextFile(path)

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "")

        return project_files

    def testMainWithoutArguments(self):
        """Tests the Main function without arguments."""
        exit_code, output = self._RunMain([])

        self.assertEqual(exit_code, 1)
        self.assertTrue(output.startswith("Solution file missing.\n\n"))
        # Python 3.14 and later can write color codes before the usage.
        self.assertIn("usage: ", output)
        self.assertIn("--with_dokany", output)

    def testMainWithSourceDirectory(self):
        """Tests the Main function with a source directory."""
        project_files = self._RunMainOnSourceDirectory([], "2010")

        self.assertIn("C:\\Python310\\include", project_files["pytest"])
        self.assertIn("..\\..\\..\\dokan\\dokan", project_files["testmount"])

    def testMainWithSourceDirectoryAndOptions(self):
        """Tests the Main function with a source directory and options."""
        arguments = [
            "--python-path",
            "C:\\NewPython",
            "--with-dokany",
            "--to",
            "2022",
        ]
        project_files = self._RunMainOnSourceDirectory(arguments, "2022")

        self.assertIn("C:\\NewPython\\include", project_files["pytest"])
        self.assertIn("..\\..\\..\\dokany\\dokan", project_files["testmount"])

    def testMainWithSourceDirectoryWithoutPythonDll(self):
        """Tests the Main function with the option to not build a Python DLL."""
        project_files = self._RunMainOnSourceDirectory(
            ["--no-python-dll", "--output-format", "2008"], "2008"
        )

        self.assertIn("libtest", project_files)
        self.assertNotIn("pytest", project_files)

    def testMainWithSolutionFile(self):
        """Tests the Main function with a solution file and options."""
        projects = [
            (
                resources.VSSolutionProject(name, f"{name:s}\\{name:s}", guid),
                test_lib.CreateProjectConfigurations(
                    ["Release"],
                    ["Win32"],
                    include_directories=["C:\\Python27\\include"],
                    linker_values_set=True,
                ),
            )
            for name, guid in (("libtest", "1-2-3-4-1"), ("pytest", "1-2-3-4-2"))
        ]
        test_cases = [
            ([], ["libtest", "pytest"], "C:\\Python310\\include", False),
            (
                ["--extend_with_x64", "--python_path", "C:\\NewPython"],
                ["libtest", "pytest"],
                "C:\\NewPython\\include",
                True,
            ),
            (["--no_python_dll"], ["libtest"], None, False),
        ]
        for arguments, expected_names, include_path, has_x64 in test_cases:
            with test_lib.TempDirectory() as temp_directory:
                solution_path = test_lib.CreateVS2008Solution(
                    temp_directory, "test", projects
                )
                with test_lib.ChangeDirectory(temp_directory):
                    exit_code, _ = self._RunMain(arguments + [solution_path])

                    names = sorted(
                        name
                        for name in os.listdir("vs2010")
                        if os.path.isdir(os.path.join("vs2010", name))
                    )
                    data = test_lib.ReadTextFile(
                        os.path.join("vs2010", names[-1], f"{names[-1]:s}.vcxproj")
                    )

            self.assertEqual(exit_code, 0)
            self.assertEqual(names, expected_names)
            self.assertEqual("x64" in data, has_x64)
            if include_path:
                self.assertIn(include_path, data)

    def testMainWithUnsupportedSolutionFile(self):
        """Tests the Main function with an unsupported solution file."""
        with test_lib.TempDirectory() as temp_directory:
            exit_code, output = self._RunMain(
                [os.path.join(temp_directory, "missing.sln")]
            )

        self.assertEqual(exit_code, 1)
        self.assertEqual(output, "Unable to convert Visual Studio solution file.\n")

    def testEntryPoint(self):
        """Tests running the script as the main module."""
        sys.argv = ["msvscpp-convert.py"]

        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as context:
                runpy.run_path(msvscpp_convert.__file__, run_name="__main__")

        self.assertEqual(context.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
