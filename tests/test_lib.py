"""Shared test case."""

import os
import shutil
import tempfile
import unittest

from vstools import resources
from vstools import writers


def skipUnlessHasTestFile(path_segments):  # pylint: disable=invalid-name
    """Decorator to skip a test if the test file does not exist.

    Args:
      path_segments (list[str]): path segments inside the test data directory.

    Returns:
      function: to invoke.
    """
    fail_unless_has_test_file = getattr(unittest, "fail_unless_has_test_file", False)

    path = os.path.join("test_data", *path_segments)
    if fail_unless_has_test_file or os.path.exists(path):
        return lambda function: function

    # Note that the message should be of type str which is different for
    # different versions of Python.
    return unittest.skip(f"missing test file: {path:s}")


class BaseTestCase(unittest.TestCase):
    """The base test case."""

    _TEST_DATA_PATH = os.path.join(os.getcwd(), "test_data")

    # Show full diff results, part of TestCase so does not follow our naming
    # conventions.
    maxDiff = None

    def _GetTestFilePath(self, path_segments):
        """Retrieves the path of a test file in the test data directory.

        Args:
          path_segments (list[str]): path segments inside the test data directory.

        Returns:
          str: path of the test file.
        """
        # Note that we need to pass the individual path segments to os.path.join
        # and not a list.
        return os.path.join(self._TEST_DATA_PATH, *path_segments)


class TempDirectory:
    """Temporary directory."""

    def __init__(self):
        """Initializes a temporary directory."""
        super().__init__()
        self.name = ""

    def __enter__(self):
        """Make this work with the 'with' statement."""
        self.name = tempfile.mkdtemp()
        return self.name

    def __exit__(self, unused_type, unused_value, unused_traceback):
        """Make this work with the 'with' statement."""
        shutil.rmtree(self.name, True)


def CreateProjectConfiguration(**attributes):
    """Creates a Visual Studio project configuration.

    Args:
      attributes (dict[str, object]): values of the configuration attributes.

    Returns:
      VSProjectConfiguration: project configuration.
    """
    project_configuration = resources.VSProjectConfiguration()
    for name, value in attributes.items():
        setattr(project_configuration, name, value)

    return project_configuration


def CreateProjectConfigurations(names, platforms, **attributes):
    """Creates Visual Studio project configurations.

    Args:
      names (list[str]): configuration names.
      platforms (list[str]): configuration platforms.
      attributes (dict[str, object]): values of the configuration attributes.

    Returns:
      VSConfigurations: configurations.
    """
    project_configurations = resources.VSConfigurations()
    for name in names:
        for platform in platforms:
            project_configuration = CreateProjectConfiguration(
                name=name, platform=platform, **attributes
            )
            project_configurations.Append(project_configuration)

    return project_configurations


def CreateFiles(directory, files):
    """Creates text files.

    Args:
      directory (str): path of the directory to create the files in.
      files (dict[str, list[str]]): lines per path of a file, where the path is
          relative to the directory and uses "/" as the path segment separator.
    """
    for relative_path, lines in files.items():
        path = os.path.join(directory, *relative_path.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)

        with open(path, "w", encoding="utf-8") as file_object:
            file_object.write("".join(f"{line:s}\n" for line in lines))


def ReadTextFile(path):
    """Reads a text file.

    Args:
      path (str): path of the file.

    Returns:
      str: content of the file without a byte order mark.
    """
    with open(path, "r", encoding="utf-8-sig") as file_object:
        return file_object.read()


def ReadTextFiles(directory):
    """Reads the text files in a directory and its sub directories.

    Args:
      directory (str): path of the directory.

    Returns:
      dict[str, str]: content per path of a file, where the path is relative to
          the directory and uses "/" as the path segment separator.
    """
    files = {}
    for parent_directory, _, filenames in os.walk(directory):
        for filename in filenames:
            path = os.path.join(parent_directory, filename)
            relative_path = os.path.relpath(path, directory)
            files[relative_path.replace(os.path.sep, "/")] = ReadTextFile(path)

    return files


def CreateVS2008Solution(directory, solution_name, projects):
    """Creates a Visual Studio 2008 solution and its project files.

    Args:
      directory (str): path of the directory to create the files in.
      solution_name (str): name of the solution.
      projects (list[tuple[VSSolutionProject, VSConfigurations]]): solution
          projects and their project configurations.

    Returns:
      str: path of the solution file.
    """
    solution_configurations = resources.VSConfigurations()
    for name in ("Release", "VSDebug"):
        solution_configurations.Append(
            resources.VSSolutionConfiguration(name=name, platform="Win32")
        )

    solution_projects = [solution_project for solution_project, _ in projects]

    solution_path = os.path.join(directory, f"{solution_name:s}.sln")

    file_writer = writers.VS2008SolutionFileWriter()
    file_writer.Open(solution_path)
    file_writer.WriteHeader()
    file_writer.WriteProjects(solution_projects)
    file_writer.WriteConfigurations(solution_configurations, solution_projects)
    file_writer.Close()

    for solution_project, project_configurations in projects:
        project_information = resources.VSProjectInformation()
        project_information.guid = solution_project.guid
        project_information.name = solution_project.name
        project_information.root_name_space = solution_project.name

        path_segments = solution_project.filename.split("\\")
        project_path = os.path.join(directory, *path_segments)
        os.makedirs(os.path.dirname(project_path), exist_ok=True)

        file_writer = writers.VS2008ProjectFileWriter()
        file_writer.Open(f"{project_path:s}.vcproj")
        file_writer.WriteHeader()
        file_writer.WriteProjectInformation(project_information)
        file_writer.WriteConfigurations(project_configurations)
        file_writer.WriteFiles([f"{solution_project.name:s}.c"], [], [])
        file_writer.WriteFooter()
        file_writer.Close()

    return solution_path


def CreateSourceDirectory(directory):
    """Creates a libyal source directory of the "libtest" solution.

    The directory contains a library, a local dependency library, a Python
    module, a .Net module, tools, tests and an existing 2008 solution.

    Args:
      directory (str): path of the directory to create the files in.
    """
    projects = [
        (
            resources.VSSolutionProject(name, filename, guid),
            CreateProjectConfigurations(["Release"], ["Win32"]),
        )
        for name, filename, guid in (
            ("libtest", "libtest\\libtest", "11111111-0000-0000-0000-000000000001"),
            ("libuna.dll", "libuna\\libuna", "11111111-0000-0000-0000-000000000002"),
        )
    ]
    solution_directory = os.path.join(directory, "msvscpp")
    os.makedirs(solution_directory)
    CreateVS2008Solution(solution_directory, "libtest", projects)

    CreateFiles(
        directory,
        {
            "configure.ac": [
                "AC_PREREQ(2.71)",
                "AC_INIT(",
                " [libtest],",
                " [20270101],",
            ],
            "libempty/empty.c": [],
            "libtest/Makefile.am": [
                "libtest_la_SOURCES = \\",
                "\tlibtest.c",
                "",
                "libtest_la_LIBADD = \\",
                "\t@LIBUNA_LIBADD@ \\",
                "\t@ZLIB_LIBADD@ \\",
                "\t@PTHREAD_LIBADD@",
            ],
            "libuna/Makefile.am": [
                "libuna_la_SOURCES = \\",
                "\tlibuna.c",
                "",
                "libuna_la_LIBADD = \\",
                "\t../libfoo/libfoo.la \\",
                "\t../pthread/pthread.la",
            ],
            "ossfuzz/Makefile.am": [],
            "pytest/Makefile.am": [],
            "pytest-python2/Makefile.am": [],
            "pytest-python3/Makefile.am": [],
            "test.net/Makefile.am": [],
            "tests/Makefile.am": ["check_PROGRAMS = \\", "\ttest_error"],
            "testtools/Makefile.am": [
                "bin_PROGRAMS = \\",
                "\ttestinfo \\",
                "\ttestmount",
            ],
        },
    )


class ChangeDirectory:
    """Changes the current working directory for the duration of a with block."""

    def __init__(self, path):
        """Initializes a change of the current working directory.

        Args:
          path (str): path of the directory to change to.
        """
        super().__init__()
        self._path = path
        self._previous_path = None

    def __enter__(self):
        """Make this work with the 'with' statement."""
        self._previous_path = os.getcwd()
        os.chdir(self._path)
        return self._path

    def __exit__(self, unused_type, unused_value, unused_traceback):
        """Make this work with the 'with' statement."""
        os.chdir(self._previous_path)
