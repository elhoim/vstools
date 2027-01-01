"""Tests for the project and solution file writer classes."""

import io
import os
import unittest

from vstools import resources
from vstools import writers

from tests import test_lib


class FileWriterTest(test_lib.BaseTestCase):
    """File writer tests."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.FileWriter()
        self.assertIsNotNone(file_writer)

    def testOpenClose(self):
        """Tests the Open and Close functions."""
        file_writer = writers.FileWriter()

        with test_lib.TempDirectory() as temp_directory:
            filename = os.path.join(temp_directory, "testfile")
            file_writer.Open(filename)

            file_writer.Close()

    def testWriteBinaryData(self):
        """Tests the WriteBinaryData function."""
        file_writer = writers.FileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteBinaryData(b"Binary data")

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = b"Binary data"
        self.assertEqual(output_data, expected_output_data)

    def testWriteLine(self):
        """Tests the WriteLine function."""
        file_writer = writers.FileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteLine("Line of text")

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = b"Line of text\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteLines(self):
        """Tests the WriteLines function."""
        file_writer = writers.FileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteLines(["First line of text", "Second line of text"])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = b"First line of text\r\nSecond line of text\r\n"
        self.assertEqual(output_data, expected_output_data)


class VS2008ProjectFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2008 project file writer test."""

    # pylint: disable=protected-access

    def testWriteConfiguration(self):
        """Tests the _WriteConfiguration function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfiguration(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(output_data.startswith(b"\t\t<Configuration\r\n"))
        self.assertTrue(output_data.endswith(b"\t\t</Configuration>\r\n"))

    def testWriteConfigurationLinkerTool(self):
        """Tests the _WriteConfigurationLinkerTool function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationLinkerTool(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\t\t\t<Tool\r\n"
            b'\t\t\t\tName="VCLinkerTool"\r\n'
            b'\t\t\t\tAdditionalLibraryDirectories="&quot;$(OutDir)&quot;"\r\n'
            b"\t\t\t/>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationOption(self):
        """Tests the _WriteConfigurationOption function."""
        project_configuration = resources.VSProjectConfiguration()
        project_configuration.compile_as = "1"

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationOption(
            project_configuration, "CompileAs", "compile_as", False, 4
        )
        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b'\t\t\t\tCompileAs="1"\r\n'
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationTool(self):
        """Tests the _WriteConfigurationTool function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationTool(
            project_configuration,
            "VCCLCompilerTool",
            file_writer._TOOL_COMPILER_CONFIGURATION_OPTIONS,
        )
        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\t\t\t<Tool\r\n"
            b'\t\t\t\tName="VCCLCompilerTool"\r\n'
            b'\t\t\t\tAdditionalIncludeDirectories=""\r\n'
            b'\t\t\t\tPreprocessorDefinitions=""\r\n'
            b'\t\t\t\tRuntimeLibrary=""\r\n'
            b'\t\t\t\tWarningLevel=""\r\n'
            b'\t\t\t\tCompileAs=""\r\n'
            b"\t\t\t/>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationToolFooter(self):
        """Tests the _WriteConfigurationToolFooter function."""
        project_configuration = resources.VSProjectConfiguration()
        project_configuration.compile_as = "1"

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationToolFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"\t\t\t/>\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationToolHeader(self):
        """Tests the _WriteConfigurationToolHeader function."""
        project_configuration = resources.VSProjectConfiguration()
        project_configuration.compile_as = "1"

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationToolHeader("VCLinkerTool")

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"\t\t\t<Tool\r\n" b'\t\t\t\tName="VCLinkerTool"\r\n'
        self.assertEqual(output_data, expected_output_data)

    def testWriteHeaderFiles(self):
        """Tests the _WriteHeaderFiles function."""
        header_files = ["test.h"]

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteHeaderFiles(header_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\t\t<Filter\r\n"
            b'\t\t\tName="Header Files"\r\n'
            b'\t\t\tFilter="h;hpp;hxx;hm;inl;inc;xsd"\r\n'
            b'\t\t\tUniqueIdentifier="{93995380-89BD-4b04-88EB-625FBE52EBFB}"\r\n'
            b"\t\t\t>\r\n"
            b"\t\t\t<File\r\n"
            b'\t\t\t\tRelativePath="test.h"\r\n'
            b"\t\t\t\t>\r\n"
            b"\t\t\t</File>\r\n"
            b"\t\t</Filter>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteResourceFiles(self):
        """Tests the _WriteResourceFiles function."""
        resource_files = ["test.rc"]

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteResourceFiles(resource_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\t\t<Filter\r\n"
            b'\t\t\tName="Resource Files"\r\n'
            b'\t\t\tFilter="rc;ico;cur;bmp;dlg;rc2;rct;bin;rgs;gif;jpg;jpeg;jpe;'
            b'resx;tiff;tif;png;wav"\r\n'
            b'\t\t\tUniqueIdentifier="{67DA6AB6-F800-4c08-8B7A-83BB121AAD01}"\r\n'
            b"\t\t\t>\r\n"
            b"\t\t\t<File\r\n"
            b'\t\t\t\tRelativePath="test.rc"\r\n'
            b"\t\t\t\t>\r\n"
            b"\t\t\t</File>\r\n"
            b"\t\t</Filter>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteSourceFiles(self):
        """Tests the _WriteSourceFiles function."""
        source_files = ["test.c"]

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteSourceFiles(source_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\t\t<Filter\r\n"
            b'\t\t\tName="Source Files"\r\n'
            b'\t\t\tFilter="cpp;c;cc;cxx;def;odl;idl;hpj;bat;asm;asmx"\r\n'
            b'\t\t\tUniqueIdentifier="{4FC737F1-C7A5-4376-A066-2A32D752A2FF}"\r\n'
            b"\t\t\t>\r\n"
            b"\t\t\t<File\r\n"
            b'\t\t\t\tRelativePath="test.c"\r\n'
            b"\t\t\t\t>\r\n"
            b"\t\t\t</File>\r\n"
            b"\t\t</Filter>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b'<?xml version="1.0" encoding="Windows-1252"?>\r\n'
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(output_data.startswith(b"\t<Configurations>\r\n"))
        self.assertTrue(
            output_data.endswith(
                b"\t</Configurations>\r\n" b"\t<References>\r\n" b"\t</References>\r\n"
            )
        )

    def testWriteDependencies(self):
        """Tests the WriteDependencies function."""
        dependencies = []
        solution_projects_by_guid = {}

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteDependencies(dependencies, solution_projects_by_guid)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteFiles(self):
        """Tests the WriteFiles function."""
        header_files = ["test.h"]
        resource_files = ["test.rc"]
        source_files = ["test.c"]

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFiles(source_files, header_files, resource_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(output_data.startswith(b"\t<Files>\r\n"))
        self.assertTrue(
            output_data.endswith(
                b"\t</Files>\r\n" b"\t<Globals>\r\n" b"\t</Globals>\r\n"
            )
        )

    def testWriteFooter(self):
        """Tests the WriteFooter function."""
        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"</VisualStudioProject>\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteProjectConfigurations(self):
        """Tests the WriteProjectConfigurations function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProjectConfigurations(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteProjectInformation(self):
        """Tests the WriteProjectInformation function."""
        project_information = resources.VSProjectInformation()

        file_writer = writers.VS2008ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProjectInformation(project_information)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"<VisualStudioProject\r\n"
            b'\tProjectType="Visual C++"\r\n'
            b'\tVersion="9,00"\r\n'
            b'\tName=""\r\n'
            b'\tProjectGUID="{}"\r\n'
            b'\tRootNamespace=""\r\n'
            b'\tTargetFrameworkVersion="131072"\r\n'
            b"\t>\r\n"
            b"\t<Platforms>\r\n"
            b"\t\t<Platform\r\n"
            b'\t\t\tName="Win32"\r\n'
            b"\t\t/>\r\n"
            b"\t</Platforms>\r\n"
            b"\t<ToolFiles>\r\n"
            b"\t</ToolFiles>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationWithLibrarianAndLinker(self):
        """Tests the _WriteConfiguration function with librarian and linker."""
        project_configuration = test_lib.CreateProjectConfiguration(
            librarian_output_file="test.lib",
            linker_values_set=True,
            name="Release",
            platform="Win32",
        )
        file_writer = writers.VS2008ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteConfiguration(project_configuration)

        lines = file_writer._file.getvalue().decode("utf-8").split("\r\n")
        self.assertEqual(lines[1], '\t\t\tName="Release|Win32"')

        tool_names = [
            line.strip()[len('Name="') : -1]
            for line in lines
            if line.startswith('\t\t\t\tName="')
        ]
        expected_tool_names = [
            "VCPreBuildEventTool",
            "VCCustomBuildTool",
            "VCXMLDataGeneratorTool",
            "VCWebServiceProxyGeneratorTool",
            "VCMIDLTool",
            "VCCLCompilerTool",
            "VCManagedResourceCompilerTool",
            "VCResourceCompilerTool",
            "VCPreLinkEventTool",
            "VCLibrarianTool",
            "VCLinkerTool",
            "VCALinkTool",
            "VCManifestTool",
            "VCXDCMakeTool",
            "VCBscMakeTool",
            "VCFxCopTool",
            "VCAppVerifierTool",
            "VCPostBuildEventTool",
        ]
        self.assertEqual(tool_names, expected_tool_names)
        self.assertIn('\t\t\t\tOutputFile="test.lib"', lines)

    def testWriteConfigurationLinkerToolWithValues(self):
        """Tests the _WriteConfigurationLinkerTool function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["b.lib", "a.lib"],
            library_directories=["C:\\lib"],
            link_incremental="1",
            target_machine="1",
        )
        file_writer = writers.VS2008ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationLinkerTool(project_configuration)

        expected_output_data = (
            b"\t\t\t<Tool\r\n"
            b'\t\t\t\tName="VCLinkerTool"\r\n'
            b'\t\t\t\tAdditionalDependencies="a.lib b.lib"\r\n'
            b'\t\t\t\tLinkIncremental="1"\r\n'
            b'\t\t\t\tAdditionalLibraryDirectories="&quot;$(OutDir)&quot;;C:\\lib"\r\n'
            b'\t\t\t\tTargetMachine="1"\r\n'
            b"\t\t\t/>\r\n"
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)

    def testWriteProjectInformationWithKeyword(self):
        """Tests the WriteProjectInformation function with a keyword."""
        project_information = resources.VSProjectInformation()
        project_information.guid = "abcd"
        project_information.keyword = "Win32Proj"
        project_information.name = "test"

        file_writer = writers.VS2008ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteProjectInformation(project_information)

        lines = file_writer._file.getvalue().split(b"\r\n")
        self.assertEqual(
            lines[3:9],
            [
                b'\tName="test"',
                b'\tProjectGUID="{ABCD}"',
                b'\tRootNamespace=""',
                b'\tKeyword="Win32Proj"',
                b'\tTargetFrameworkVersion="131072"',
                b"\t>",
            ],
        )

    def testWriteConfigurationsInSortedOrder(self):
        """Tests the WriteConfigurations function with configurations."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["VSDebug", "Release"], ["Win32"]
        )
        file_writer = writers.VS2008ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(project_configurations)

        lines = file_writer._file.getvalue().split(b"\r\n")
        self.assertEqual(
            [line for line in lines if line.startswith(b"\t\t\tName=")],
            [b'\t\t\tName="Release|Win32"', b'\t\t\tName="VSDebug|Win32"'],
        )


class VSProjectFileWriterTestCase(test_lib.BaseTestCase):
    """Shared functions of the .vcxproj project file writer tests."""

    # pylint: disable=protected-access

    def _CheckItemDefinitionGroupSections(self, file_writer_class):
        """Checks which sections _WriteItemDefinitionGroup writes.

        Args:
          file_writer_class (type): class of the project file writer.
        """
        test_cases = [
            ({}, []),
            ({"librarian_output_file": "a.lib"}, ["    <Lib>"]),
            ({"linker_values_set": True}, ["    <Link>"]),
            ({"output_type": "1"}, ["    <Link>"]),
        ]
        for attributes, expected_sections in test_cases:
            project_configuration = test_lib.CreateProjectConfiguration(**attributes)
            file_writer = file_writer_class()
            file_writer._file = io.BytesIO()

            file_writer._WriteItemDefinitionGroup(project_configuration)

            sections = [
                line
                for line in self._GetLines(file_writer)
                if line in ("    <Lib>", "    <Link>")
            ]
            self.assertEqual(sections, expected_sections, msg=attributes)

    def _GetLines(self, file_writer):
        """Retrieves the lines written by a file writer.

        Args:
          file_writer (FileWriter): file writer.

        Returns:
          list[str]: lines.
        """
        return file_writer._file.getvalue().decode("utf-8").split("\r\n")[:-1]


class VS2010ProjectFileWriterTest(VSProjectFileWriterTestCase):
    """Visual Studio 2010 project file writer test."""

    # pylint: disable=protected-access

    # TODO: add tests for _WriteBasicRuntimeChecks

    def testWriteClCompileSection(self):
        """Tests the _WriteClCompileSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteClCompileSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"    </ClCompile>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteClCompileSectionFooter
    # TODO: add tests for _WriteClCompileSectionHeader
    # TODO: add tests for _WriteCompileAs

    def testWriteConfigurationPropertyGroup(self):
        """Tests the _WriteConfigurationPropertyGroup function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroup(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'=='|'\""
            b' Label="Configuration">\r\n'
            b"    <ConfigurationType></ConfigurationType>\r\n"
            b"    <PlatformToolset>v100</PlatformToolset>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationPropertyGroupFooter(self):
        """Tests the _WriteConfigurationPropertyGroupFooter function."""
        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroupFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"  </PropertyGroup>\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationPropertyGroupHeader(self):
        """Tests the _WriteConfigurationPropertyGroupHeader function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroupHeader(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'=='|'\" "
            b'Label="Configuration">\r\n'
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteFunctionLevelLinking

    def testWriteHeaderFiles(self):
        """Tests the _WriteHeaderFiles function."""
        header_files = ["test.h"]

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteHeaderFiles(header_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemGroup>\r\n"
            b'    <ClInclude Include="test.h" />\r\n'
            b"  </ItemGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteIntrinsicFunctions

    def testWriteItemDefinitionGroup(self):
        """Tests the _WriteItemDefinitionGroup function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteItemDefinitionGroup(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemDefinitionGroup"
            b" Condition=\"'$(Configuration)|$(Platform)'=='|'\">\r\n"
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"    </ClCompile>\r\n"
            b"  </ItemDefinitionGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteItemDefinitionGroupFooter(self):
        """Tests the _WriteItemDefinitionGroupFooter function."""
        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteItemDefinitionGroupFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"  </ItemDefinitionGroup>\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteItemDefinitionGroupHeader(self):
        """Tests the _WriteItemDefinitionGroupHeader function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteItemDefinitionGroupHeader(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemDefinitionGroup"
            b" Condition=\"'$(Configuration)|$(Platform)'=='|'\">\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteLibrarianSection(self):
        """Tests the _WriteLibrarianSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteLibrarianSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <Lib>\r\n"
            b"      <OutputFile></OutputFile>\r\n"
            b"      <ModuleDefinitionFile>\r\n"
            b"      </ModuleDefinitionFile>\r\n"
            b"    </Lib>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteLinkerSection(self):
        """Tests the _WriteLinkerSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"    <Link>\r\n" b"    </Link>\r\n"
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteOptimization

    def testWriteOutIntDirConditions(self):
        """Tests the _WriteOutIntDirConditions function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)
        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteOutIntDirPropertyGroups(self):
        """Tests the _WriteOutIntDirPropertyGroups function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirPropertyGroups(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <PropertyGroup>\r\n"
            b"    <_ProjectFileVersion>10.0.40219.1</_ProjectFileVersion>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WritePreprocessorDefinitions

    def testWriteResourceFiles(self):
        """Tests the _WriteResourceFiles function."""
        resource_files = ["test.rc"]

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteResourceFiles(resource_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemGroup>\r\n"
            b'    <ResourceCompile Include="test.rc" />\r\n'
            b"  </ItemGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteRuntimeLibrary
    # TODO: add tests for _WriteSmallerTypeCheck

    def testWriteSourceFiles(self):
        """Tests the _WriteSourceFiles function."""
        source_files = ["test.c"]

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteSourceFiles(source_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemGroup>\r\n"
            b'    <ClCompile Include="test.c" />\r\n'
            b"  </ItemGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    # TODO: add tests for _WriteTreatWarningAsError
    # TODO: add tests for _WriteWarningLevel
    # TODO: add tests for _WriteWholeProgramOptimization

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(
            output_data.startswith(
                b'  <Import Project="$(VCTargetsPath)\\'
                b'Microsoft.Cpp.Default.props" />\r\n'
            )
        )
        self.assertTrue(output_data.endswith(b"  </PropertyGroup>\r\n"))

    def testWriteDependencies(self):
        """Tests the WriteDependencies function."""
        dependencies = []
        solution_projects_by_guid = {}

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteDependencies(dependencies, solution_projects_by_guid)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteFiles(self):
        """Tests the WriteFiles function."""
        header_files = ["test.h"]
        resource_files = ["test.rc"]
        source_files = ["test.c"]

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFiles(source_files, header_files, resource_files)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(output_data.startswith(b"  <ItemGroup>\r\n"))
        self.assertTrue(output_data.endswith(b"  </ItemGroup>\r\n"))

    def testWriteFooter(self):
        """Tests the WriteFooter function."""
        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertTrue(output_data.endswith(b"</Project>"))

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b'\xef\xbb\xbf<?xml version="1.0" encoding="utf-8"?>\r\n'
            b'<Project DefaultTargets="Build" ToolsVersion="4.0" '
            b'xmlns="http://schemas.microsoft.com/developer/msbuild/2003">\r\n'
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProjectConfigurations(self):
        """Tests the WriteProjectConfigurations function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProjectConfigurations(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b'  <ItemGroup Label="ProjectConfigurations">\r\n' b"  </ItemGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProjectInformation(self):
        """Tests the WriteProjectInformation function."""
        project_information = resources.VSProjectInformation()

        file_writer = writers.VS2010ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProjectInformation(project_information)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b'  <PropertyGroup Label="Globals">\r\n'
            b"    <ProjectGuid>{}</ProjectGuid>\r\n"
            b"    <RootNamespace></RootNamespace>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteAdditionalIncludeDirectories(self):
        """Tests the _WriteAdditionalIncludeDirectories function."""
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        for include_directories in (["&quot;a&quot;", "b"], ["c;"], []):
            project_configuration = test_lib.CreateProjectConfiguration(
                include_directories=include_directories
            )
            file_writer._WriteAdditionalIncludeDirectories(project_configuration)

        expected_lines = [
            f"      <AdditionalIncludeDirectories>{value:s}"
            f"%(AdditionalIncludeDirectories)</AdditionalIncludeDirectories>"
            for value in ("a;b;", "c;", "")
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteClCompileSectionWithValues(self):
        """Tests the _WriteClCompileSection function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            basic_runtime_checks="3",
            compile_as="1",
            debug_information_format="3",
            enable_function_level_linking="true",
            enable_intrinsic_functions="false",
            optimization="2",
            precompiled_header="2",
            preprocessor_definitions="WIN32",
            runtime_library="2",
            smaller_type_check="true",
            warning_as_error="true",
            warning_level="4",
            whole_program_optimization="1",
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteClCompileSection(project_configuration)

        expected_lines = [
            "    <ClCompile>",
            "      <Optimization>MaxSpeed</Optimization>",
            "      <IntrinsicFunctions>false</IntrinsicFunctions>",
            "      <WholeProgramOptimization>true</WholeProgramOptimization>",
            (
                "      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
                "</AdditionalIncludeDirectories>"
            ),
            (
                "      <PreprocessorDefinitions>WIN32;%(PreprocessorDefinitions)"
                "</PreprocessorDefinitions>"
            ),
            "      <BasicRuntimeChecks>EnableFastChecks</BasicRuntimeChecks>",
            "      <SmallerTypeCheck>true</SmallerTypeCheck>",
            "      <RuntimeLibrary>MultiThreadedDLL</RuntimeLibrary>",
            "      <FunctionLevelLinking>true</FunctionLevelLinking>",
            "      <PrecompiledHeader></PrecompiledHeader>",
            "      <WarningLevel>Level4</WarningLevel>",
            "      <TreatWarningAsError>true</TreatWarningAsError>",
            "      <DebugInformationFormat>ProgramDatabase</DebugInformationFormat>",
            "      <CompileAs>CompileAsC</CompileAs>",
            "    </ClCompile>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteValuesOfZero(self):
        """Tests writing debug information and precompiled header values of 0."""
        project_configuration = test_lib.CreateProjectConfiguration(
            debug_information_format="0", precompiled_header="0"
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WritePrecompiledHeader(project_configuration)
        file_writer._WriteDebugInformationFormat(project_configuration)

        expected_lines = [
            "      <PrecompiledHeader>",
            "      </PrecompiledHeader>",
            "      <DebugInformationFormat>",
            "      </DebugInformationFormat>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteConfigurationPropertyGroupWithValues(self):
        """Tests the _WriteConfigurationPropertyGroup function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            character_set="1",
            managed_extensions="1",
            name="Release",
            output_type="2",
            platform="x64",
            whole_program_optimization="1",
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroup(project_configuration)

        expected_lines = [
            "    <ConfigurationType>DynamicLibrary</ConfigurationType>",
            "    <CharacterSet>Unicode</CharacterSet>",
            "    <CLRSupport>true</CLRSupport>",
            "    <WholeProgramOptimization>true</WholeProgramOptimization>",
            "    <PlatformToolset>Windows7.1SDK</PlatformToolset>",
            "  </PropertyGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer)[1:], expected_lines)

    def testWriteLibrarianSectionWithValues(self):
        """Tests the _WriteLibrarianSection function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            librarian_ignore_defaults="false",
            librarian_output_file="$(OutDir)\\test.lib",
            module_definition_file="test.def",
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLibrarianSection(project_configuration)

        expected_lines = [
            "    <Lib>",
            "      <OutputFile>$(OutDir)test.lib</OutputFile>",
            "      <ModuleDefinitionFile>test.def</ModuleDefinitionFile>",
            "      <IgnoreAllDefaultLibraries>false</IgnoreAllDefaultLibraries>",
            "    </Lib>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteLinkerSectionWithValues(self):
        """Tests the _WriteLinkerSection function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["b.lib", "$(OutDir)\\a.lib"],
            data_execution_prevention="2",
            enable_comdat_folding="2",
            fixed_base_address="0",
            generate_debug_information="true",
            import_library="$(OutDir)\\test.lib",
            library_directories=["&quot;$(OutDir)&quot;", "C:\\lib"],
            linker_output_file="$(OutDir)\\test.dll",
            module_definition_file="test.def",
            optimize_references="2",
            randomized_base_address="2",
            sub_system="1",
            target_machine="1",
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>$(OutDir)a.lib;b.lib;"
                "%(AdditionalDependencies)</AdditionalDependencies>"
            ),
            "      <OutputFile>$(OutDir)test.dll</OutputFile>",
            "      <ModuleDefinitionFile>test.def</ModuleDefinitionFile>",
            (
                "      <AdditionalLibraryDirectories>$(OutDir);C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <GenerateDebugInformation>true</GenerateDebugInformation>",
            "      <SubSystem>Console</SubSystem>",
            "      <OptimizeReferences>true</OptimizeReferences>",
            "      <EnableCOMDATFolding>true</EnableCOMDATFolding>",
            "      <RandomizedBaseAddress>true</RandomizedBaseAddress>",
            "      <FixedBaseAddress>",
            "      </FixedBaseAddress>",
            "      <DataExecutionPrevention>true</DataExecutionPrevention>",
            "      <ImportLibrary>$(OutDir)test.lib</ImportLibrary>",
            "      <TargetMachine>MachineX86</TargetMachine>",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteLinkerSectionWithValuesOfZero(self):
        """Tests the _WriteLinkerSection function with values of 0."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["a.lib;"],
            data_execution_prevention="0",
            enable_comdat_folding="0",
            library_directories=["C:\\lib;"],
            optimize_references="0",
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>a.lib;%(AdditionalDependencies)"
                "</AdditionalDependencies>"
            ),
            (
                "      <AdditionalLibraryDirectories>C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <OptimizeReferences>",
            "      </OptimizeReferences>",
            "      <EnableCOMDATFolding>",
            "      </EnableCOMDATFolding>",
            "      <DataExecutionPrevention>",
            "      </DataExecutionPrevention>",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteItemDefinitionGroupSections(self):
        """Tests which sections _WriteItemDefinitionGroup writes."""
        self._CheckItemDefinitionGroupSections(writers.VS2010ProjectFileWriter)

    def testWriteOutIntDirPropertyGroupsWithPlatforms(self):
        """Tests the _WriteOutIntDirPropertyGroups function with two platforms."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["x64", "Win32"], link_incremental="1"
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirPropertyGroups(project_configurations)

        condition = "Condition=\"'$(Configuration)|$(Platform)'=='Release|{0:s}'\""
        win32_condition = condition.format("Win32")
        x64_condition = condition.format("x64")
        output_path = "$(Configuration)\\$(Platform)\\"
        expected_lines = [
            "  <PropertyGroup>",
            "    <_ProjectFileVersion>10.0.40219.1</_ProjectFileVersion>",
            f"    <OutDir {win32_condition:s}>$(SolutionDir){output_path:s}</OutDir>",
            f"    <OutDir {x64_condition:s}>$(SolutionDir){output_path:s}</OutDir>",
            f"    <IntDir {win32_condition:s}>{output_path:s}</IntDir>",
            f"    <IntDir {x64_condition:s}>{output_path:s}</IntDir>",
            f"    <LinkIncremental {win32_condition:s}>false</LinkIncremental>",
            f"    <LinkIncremental {x64_condition:s}>false</LinkIncremental>",
            "  </PropertyGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteFileItemGroups(self):
        """Tests writing the item groups of the files."""
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteFiles(["a.c", "b.c"], ["a.h"], ["a.rc"])

        expected_lines = [
            "  <ItemGroup>",
            '    <ClCompile Include="a.c" />',
            '    <ClCompile Include="b.c" />',
            "  </ItemGroup>",
            "  <ItemGroup>",
            '    <ClInclude Include="a.h" />',
            "  </ItemGroup>",
            "  <ItemGroup>",
            '    <ResourceCompile Include="a.rc" />',
            "  </ItemGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteDependenciesSortedByName(self):
        """Tests the WriteDependencies function with dependencies."""
        solution_projects_by_guid = {
            "2222": resources.VSSolutionProject("zlib", "zlib\\zlib", "2222"),
            "1111": resources.VSSolutionProject("bzip2", "bzip2\\bzip2", "1111"),
        }
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteDependencies(["2222", "1111"], solution_projects_by_guid)

        expected_lines = ["  <ItemGroup>"]
        for name, guid in (("bzip2", "1111"), ("zlib", "2222")):
            expected_lines.extend(
                [
                    f'    <ProjectReference Include="..\\{name:s}\\{name:s}.vcxproj">',
                    f"      <Project>{{{guid:s}}}</Project>",
                    "      <ReferenceOutputAssembly>false</ReferenceOutputAssembly>",
                    "    </ProjectReference>",
                ]
            )
        expected_lines.append("  </ItemGroup>")
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteConfigurationsWithConfiguration(self):
        """Tests the WriteConfigurations function with a configuration."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["Win32"], link_incremental="1", output_type="4"
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(project_configurations)

        condition = "Condition=\"'$(Configuration)|$(Platform)'=='Release|Win32'\""
        expected_lines = [
            '  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.Default.props" />',
            f'  <PropertyGroup {condition:s} Label="Configuration">',
            "    <ConfigurationType>StaticLibrary</ConfigurationType>",
            "    <PlatformToolset>v100</PlatformToolset>",
            "  </PropertyGroup>",
            '  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.props" />',
            '  <ImportGroup Label="ExtensionSettings">',
            "  </ImportGroup>",
            f'  <ImportGroup {condition:s} Label="PropertySheets">',
            (
                '    <Import Project="$(UserRootDir)\\Microsoft.Cpp.$(Platform)'
                '.user.props" Condition="exists(\'$(UserRootDir)\\Microsoft.Cpp'
                '.$(Platform).user.props\')" Label="LocalAppDataPlatform" />'
            ),
            "  </ImportGroup>",
            '  <PropertyGroup Label="UserMacros" />',
            "  <PropertyGroup>",
            "    <_ProjectFileVersion>10.0.40219.1</_ProjectFileVersion>",
            f"    <OutDir {condition:s}>$(SolutionDir)$(Configuration)\\</OutDir>",
            f"    <IntDir {condition:s}>$(Configuration)\\</IntDir>",
            f"    <LinkIncremental {condition:s}>false</LinkIncremental>",
            "  </PropertyGroup>",
            f"  <ItemDefinitionGroup {condition:s}>",
        ]
        lines = self._GetLines(file_writer)
        self.assertEqual(lines[: len(expected_lines)], expected_lines)
        self.assertEqual(lines[-1], "  </ItemDefinitionGroup>")

    def testWriteConfigurationsOrder(self):
        """Tests the order of the configurations of WriteConfigurations."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release", "VSDebug"], ["Win32"]
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(project_configurations)

        names = [
            (line.split()[0], line.split("=='")[1].split("|")[0])
            for line in self._GetLines(file_writer)
            if line.startswith(("  <PropertyGroup C", "  <ItemDefinitionGroup C"))
        ]
        # Property groups are in reverse order of name, unlike definition groups.
        expected_names = [
            ("<PropertyGroup", "VSDebug"),
            ("<PropertyGroup", "Release"),
            ("<ItemDefinitionGroup", "Release"),
            ("<ItemDefinitionGroup", "VSDebug"),
        ]
        self.assertEqual(names, expected_names)

    def testWriteProjectConfigurationsWithConfiguration(self):
        """Tests the WriteProjectConfigurations function with a configuration."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["x64"]
        )
        file_writer = writers.VS2010ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteProjectConfigurations(project_configurations)

        expected_lines = [
            '  <ItemGroup Label="ProjectConfigurations">',
            '    <ProjectConfiguration Include="Release|x64">',
            "      <Configuration>Release</Configuration>",
            "      <Platform>x64</Platform>",
            "    </ProjectConfiguration>",
            "  </ItemGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)


class VS2012ProjectFileWriterTest(VSProjectFileWriterTestCase):
    """Visual Studio 2012 project file writer test."""

    # pylint: disable=protected-access

    def testWriteClCompileSection(self):
        """Tests the _WriteClCompileSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteClCompileSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"    </ClCompile>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationPropertyGroup(self):
        """Tests the _WriteConfigurationPropertyGroup function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroup(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'=='|'\""
            b' Label="Configuration">\r\n'
            b"    <ConfigurationType></ConfigurationType>\r\n"
            b"    <PlatformToolset>v110</PlatformToolset>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteItemDefinitionGroup(self):
        """Tests the _WriteItemDefinitionGroup function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteItemDefinitionGroup(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <ItemDefinitionGroup "
            b"Condition=\"'$(Configuration)|$(Platform)'=='|'\">\r\n"
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"    </ClCompile>\r\n"
            b"  </ItemDefinitionGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteLibrarianSection(self):
        """Tests the _WriteLibrarianSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteLibrarianSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <Lib>\r\n"
            b"      <OutputFile></OutputFile>\r\n"
            b"      <ModuleDefinitionFile />\r\n"
            b"    </Lib>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteLinkerSection(self):
        """Tests the _WriteLinkerSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = b"    <Link>\r\n" b"    </Link>\r\n"
        self.assertEqual(output_data, expected_output_data)

    def testWriteOutIntDirConditions(self):
        """Tests the _WriteOutIntDirConditions function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)
        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteOutIntDirPropertyGroups(self):
        """Tests the _WriteOutIntDirPropertyGroups function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2012ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirPropertyGroups(project_configurations)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <PropertyGroup>\r\n"
            b"    <_ProjectFileVersion>11.0.61030.0</_ProjectFileVersion>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationPropertyGroupWithValues(self):
        """Tests the _WriteConfigurationPropertyGroup function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            character_set="1",
            managed_extensions="1",
            name="Release",
            output_type="4",
            platform="x64",
            whole_program_optimization="0",
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroup(project_configuration)

        expected_lines = [
            "    <ConfigurationType>StaticLibrary</ConfigurationType>",
            "    <PlatformToolset>v110</PlatformToolset>",
            "    <CharacterSet>Unicode</CharacterSet>",
            "    <CLRSupport>true</CLRSupport>",
            "    <WholeProgramOptimization>false</WholeProgramOptimization>",
            "  </PropertyGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer)[1:], expected_lines)

    def testWriteValues(self):
        """Tests writing debug information format and precompiled header."""
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        for value in ("0", "3"):
            project_configuration = test_lib.CreateProjectConfiguration(
                debug_information_format=value, precompiled_header=value
            )
            file_writer._WriteDebugInformationFormat(project_configuration)
            file_writer._WritePrecompiledHeader(project_configuration)

        expected_lines = [
            "      <DebugInformationFormat />",
            "      <PrecompiledHeader />",
            "      <DebugInformationFormat>ProgramDatabase</DebugInformationFormat>",
            "      <PrecompiledHeader></PrecompiledHeader>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteItemDefinitionGroupSections(self):
        """Tests which sections _WriteItemDefinitionGroup writes."""
        self._CheckItemDefinitionGroupSections(writers.VS2012ProjectFileWriter)

    def testWriteLibrarianSectionWithValues(self):
        """Tests the _WriteLibrarianSection function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            librarian_ignore_defaults="false",
            librarian_output_file="$(OutDir)\\test.lib",
            module_definition_file="test.def",
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLibrarianSection(project_configuration)

        expected_lines = [
            "    <Lib>",
            "      <OutputFile>$(OutDir)test.lib</OutputFile>",
            "      <ModuleDefinitionFile>test.def</ModuleDefinitionFile>",
            "      <IgnoreAllDefaultLibraries>false</IgnoreAllDefaultLibraries>",
            "    </Lib>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteLinkerSectionWithValues(self):
        """Tests the _WriteLinkerSection function with values."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["b.lib", "$(OutDir)\\a.lib"],
            data_execution_prevention="1",
            enable_comdat_folding="2",
            fixed_base_address="0",
            generate_debug_information="true",
            import_library="$(OutDir)\\test.lib",
            library_directories=["&quot;$(OutDir)&quot;", "C:\\lib"],
            linker_output_file="$(OutDir)\\test.dll",
            linker_values_set=True,
            module_definition_file="test.def",
            optimize_references="2",
            randomized_base_address="1",
            sub_system="1",
            target_machine="2",
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>$(OutDir)a.lib;b.lib;"
                "%(AdditionalDependencies)</AdditionalDependencies>"
            ),
            "      <OutputFile>$(OutDir)test.dll</OutputFile>",
            "      <ModuleDefinitionFile>test.def</ModuleDefinitionFile>",
            (
                "      <AdditionalLibraryDirectories>$(OutDir);C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <GenerateDebugInformation>true</GenerateDebugInformation>",
            "      <SubSystem>Console</SubSystem>",
            "      <OptimizeReferences>true</OptimizeReferences>",
            "      <EnableCOMDATFolding>true</EnableCOMDATFolding>",
            "      <RandomizedBaseAddress>false</RandomizedBaseAddress>",
            "      <FixedBaseAddress />",
            "      <DataExecutionPrevention>false</DataExecutionPrevention>",
            "      <TargetMachine>MachineX64</TargetMachine>",
            "      <ImportLibrary>$(OutDir)test.lib</ImportLibrary>",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteLinkerSectionWithValuesOfZero(self):
        """Tests the _WriteLinkerSection function with values of 0."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["a.lib;"],
            data_execution_prevention="0",
            enable_comdat_folding="0",
            library_directories=["C:\\lib;"],
            optimize_references="0",
            target_machine="1",
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        # The target machine is only written when linker values are set.
        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>a.lib;%(AdditionalDependencies)"
                "</AdditionalDependencies>"
            ),
            (
                "      <AdditionalLibraryDirectories>C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <OptimizeReferences />",
            "      <EnableCOMDATFolding />",
            "      <DataExecutionPrevention />",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteOutIntDirConditionsWithPlatforms(self):
        """Tests the _WriteOutIntDirConditions function with two platforms."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["x64", "Win32"], linker_values_set=True
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)

        expected_lines = []
        for platform in ("Win32", "x64"):
            expected_lines.extend(
                [
                    (
                        "  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'"
                        f"=='Release|{platform:s}'\">"
                    ),
                    (
                        "    <OutDir>$(SolutionDir)$(Configuration)\\$(Platform)\\"
                        "</OutDir>"
                    ),
                    "    <IntDir>$(Configuration)\\$(Platform)\\</IntDir>",
                    "    <LinkIncremental>false</LinkIncremental>",
                    "  </PropertyGroup>",
                ]
            )
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteOutIntDirPropertyGroupsWithPlatform(self):
        """Tests the _WriteOutIntDirPropertyGroups function with one platform."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["Win32"]
        )
        file_writer = writers.VS2012ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirPropertyGroups(project_configurations)

        expected_lines = [
            "  <PropertyGroup>",
            "    <_ProjectFileVersion>11.0.61030.0</_ProjectFileVersion>",
            "  </PropertyGroup>",
            (
                "  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'"
                "=='Release|Win32'\">"
            ),
            "    <OutDir>$(SolutionDir)$(Configuration)\\</OutDir>",
            "    <IntDir>$(Configuration)\\</IntDir>",
            "  </PropertyGroup>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)


class VS2013ProjectFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2013 project file writer test."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.VS2013ProjectFileWriter()
        self.assertIsNotNone(file_writer)


class VS2015ProjectFileWriterTest(VSProjectFileWriterTestCase):
    """Visual Studio 2015 project file writer test."""

    # pylint: disable=protected-access

    def testWriteOutIntDirConditions(self):
        """Tests the _WriteOutIntDirConditions function."""
        project_configurations = resources.VSConfigurations()

        file_writer = writers.VS2015ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)
        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteOutIntDirConditionsWithPlatforms(self):
        """Tests the _WriteOutIntDirConditions function with two platforms."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["x64", "Win32"]
        )
        file_writer = writers.VS2015ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)

        expected_lines = []
        for platform in ("Win32", "x64"):
            expected_lines.extend(
                [
                    (
                        "  <PropertyGroup Condition=\"'$(Configuration)|$(Platform)'"
                        f"=='Release|{platform:s}'\">"
                    ),
                    (
                        "    <OutDir>$(SolutionDir)$(Configuration)\\$(Platform)\\"
                        "</OutDir>"
                    ),
                    "    <IntDir>$(Configuration)\\$(Platform)\\</IntDir>",
                    "  </PropertyGroup>",
                ]
            )
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteOutIntDirConditionsWithPlatform(self):
        """Tests the _WriteOutIntDirConditions function with one platform."""
        project_configurations = test_lib.CreateProjectConfigurations(
            ["Release"], ["Win32"]
        )
        file_writer = writers.VS2015ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteOutIntDirConditions("Release", project_configurations)

        lines = file_writer._file.getvalue().split(b"\r\n")
        self.assertEqual(
            lines[1:],
            [
                b"    <OutDir>$(SolutionDir)$(Configuration)\\</OutDir>",
                b"    <IntDir>$(Configuration)\\</IntDir>",
                b"  </PropertyGroup>",
                b"",
            ],
        )


class VS2017ProjectFileWriterTest(VSProjectFileWriterTestCase):
    """Visual Studio 2017 project file writer test."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.VS2017ProjectFileWriter()
        self.assertIsNotNone(file_writer)

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2017ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        expected_output_data = (
            b'<?xml version="1.0" encoding="utf-8"?>\r\n'
            b'<Project DefaultTargets="Build" ToolsVersion="15.0" '
            b'xmlns="http://schemas.microsoft.com/developer/msbuild/2003">\r\n'
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)

    def testWriteItemDefinitionGroup(self):
        """Tests which sections _WriteItemDefinitionGroup writes."""
        self._CheckItemDefinitionGroupSections(writers.VS2017ProjectFileWriter)

    def testWriteLinkerSection(self):
        """Tests the _WriteLinkerSection function."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["b.lib", "$(OutDir)\\a.lib"],
            data_execution_prevention="2",
            enable_comdat_folding="2",
            fixed_base_address="0",
            generate_debug_information="true",
            import_library="$(OutDir)\\test.lib",
            library_directories=["&quot;$(OutDir)&quot;", "C:\\lib"],
            linker_output_file="$(OutDir)\\test.exe",
            module_definition_file="test.def",
            optimize_references="2",
            output_type="1",
            randomized_base_address="2",
            sub_system="0",
            target_machine="1",
        )
        file_writer = writers.VS2017ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>$(OutDir)a.lib;b.lib;"
                "%(AdditionalDependencies)</AdditionalDependencies>"
            ),
            "      <OutputFile>$(OutDir)test.exe</OutputFile>",
            "      <ModuleDefinitionFile>test.def</ModuleDefinitionFile>",
            (
                "      <AdditionalLibraryDirectories>$(OutDir);C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <GenerateDebugInformation>true</GenerateDebugInformation>",
            "      <SubSystem>NotSet</SubSystem>",
            "      <OptimizeReferences>true</OptimizeReferences>",
            "      <EnableCOMDATFolding>true</EnableCOMDATFolding>",
            "      <RandomizedBaseAddress>true</RandomizedBaseAddress>",
            "      <FixedBaseAddress>",
            "      </FixedBaseAddress>",
            "      <DataExecutionPrevention>true</DataExecutionPrevention>",
            "      <ImportLibrary>$(OutDir)test.lib</ImportLibrary>",
            "      <TargetMachine>MachineX86</TargetMachine>",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteLinkerSectionWithValuesOfZero(self):
        """Tests the _WriteLinkerSection function with values of 0."""
        project_configuration = test_lib.CreateProjectConfiguration(
            additional_dependencies=["a.lib;"],
            data_execution_prevention="0",
            enable_comdat_folding="0",
            library_directories=["C:\\lib;"],
            optimize_references="0",
            output_type="2",
        )
        file_writer = writers.VS2017ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteLinkerSection(project_configuration)

        # An import library is added for output that is not an application.
        expected_lines = [
            "    <Link>",
            (
                "      <AdditionalDependencies>a.lib;%(AdditionalDependencies)"
                "</AdditionalDependencies>"
            ),
            (
                "      <AdditionalLibraryDirectories>C:\\lib;"
                "%(AdditionalLibraryDirectories)</AdditionalLibraryDirectories>"
            ),
            "      <OptimizeReferences>",
            "      </OptimizeReferences>",
            "      <EnableCOMDATFolding>",
            "      </EnableCOMDATFolding>",
            "      <DataExecutionPrevention>",
            "      </DataExecutionPrevention>",
            "      <ImportLibrary>$(OutDir)$(ProjectName).lib</ImportLibrary>",
            "    </Link>",
        ]
        self.assertEqual(self._GetLines(file_writer), expected_lines)

    def testWriteOutIntDirConditions(self):
        """Tests the _WriteOutIntDirConditions function."""
        test_cases = [
            (["Win32"], "1", "$(Configuration)\\"),
            (["Win32", "x64"], "2", "$(Configuration)\\$(Platform)\\"),
        ]
        for platforms, output_type, output_path in test_cases:
            project_configurations = test_lib.CreateProjectConfigurations(
                ["Release"], platforms, output_type=output_type
            )
            file_writer = writers.VS2017ProjectFileWriter()
            file_writer._file = io.BytesIO()

            file_writer._WriteOutIntDirConditions("Release", project_configurations)

            expected_lines = []
            for platform in platforms:
                expected_lines.extend(
                    [
                        (
                            "  <PropertyGroup Condition=\"'$(Configuration)|"
                            f"$(Platform)'=='Release|{platform:s}'\">"
                        ),
                        f"    <OutDir>$(SolutionDir){output_path:s}</OutDir>",
                        f"    <IntDir>{output_path:s}</IntDir>",
                    ]
                )
                # Link incremental is only written for applications.
                if output_type == "1":
                    expected_lines.append(
                        "    <LinkIncremental>false</LinkIncremental>"
                    )
                expected_lines.append("  </PropertyGroup>")

            self.assertEqual(self._GetLines(file_writer), expected_lines)


class VS2019ProjectFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2019 project file writer test."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.VS2019ProjectFileWriter()
        self.assertIsNotNone(file_writer)


class VS2022ProjectFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2022 project file writer test."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.VS2022ProjectFileWriter()
        self.assertIsNotNone(file_writer)

    def testWriteClCompileSection(self):
        """Tests the _WriteClCompileSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2022ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteClCompileSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"      <SDLCheck>false</SDLCheck>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <ConformanceMode>true</ConformanceMode>\r\n"
            b"    </ClCompile>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurationPropertyGroup(self):
        """Tests the _WriteConfigurationPropertyGroup function."""
        project_configuration = test_lib.CreateProjectConfiguration(
            character_set="1",
            managed_extensions="1",
            name="Release",
            output_type="1",
            platform="x64",
            whole_program_optimization="1",
        )
        file_writer = writers.VS2022ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteConfigurationPropertyGroup(project_configuration)

        lines = file_writer._file.getvalue().split(b"\r\n")
        self.assertEqual(
            lines[1:],
            [
                b"    <ConfigurationType>Application</ConfigurationType>",
                b"    <PlatformToolset>v143</PlatformToolset>",
                b"    <CharacterSet>Unicode</CharacterSet>",
                b"    <CLRSupport>true</CLRSupport>",
                b"    <WholeProgramOptimization>true</WholeProgramOptimization>",
                b"  </PropertyGroup>",
                b"",
            ],
        )

    def testWriteProjectInformation(self):
        """Tests the WriteProjectInformation function."""
        project_information = resources.VSProjectInformation()
        project_information.guid = "abcd"
        project_information.root_name_space = "test"

        file_writer = writers.VS2022ProjectFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteProjectInformation(project_information)

        expected_output_data = (
            b'  <PropertyGroup Label="Globals">\r\n'
            b"    <VCProjectVersion>17.0</VCProjectVersion>\r\n"
            b"    <ProjectGuid>{abcd}</ProjectGuid>\r\n"
            b"    <RootNamespace>test</RootNamespace>\r\n"
            b"  </PropertyGroup>\r\n"
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)


class VS2026ProjectFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2026 project file writer test."""

    # pylint: disable=protected-access

    def testInitialize(self):
        """Tests the __init__ function."""
        file_writer = writers.VS2026ProjectFileWriter()
        self.assertIsNotNone(file_writer)

    def testWriteClCompileSection(self):
        """Tests the _WriteClCompileSection function."""
        project_configuration = resources.VSProjectConfiguration()

        file_writer = writers.VS2026ProjectFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteClCompileSection(project_configuration)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"    <ClCompile>\r\n"
            b"      <AdditionalIncludeDirectories>%(AdditionalIncludeDirectories)"
            b"</AdditionalIncludeDirectories>\r\n"
            b"      <RuntimeLibrary></RuntimeLibrary>\r\n"
            b"      <WarningLevel></WarningLevel>\r\n"
            b"      <SDLCheck>false</SDLCheck>\r\n"
            b"      <PreprocessorDefinitions>%(PreprocessorDefinitions)"
            b"</PreprocessorDefinitions>\r\n"
            b"      <ConformanceMode>true</ConformanceMode>\r\n"
            b"      <LanguageStandard>Default</LanguageStandard>\r\n"
            b"    </ClCompile>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VSSolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio solution file writer test."""

    # pylint: disable=protected-access

    def testWriteFooter(self):
        """Tests the WriteFooter function."""
        file_writer = writers.VSSolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteSolutionProperties(self):
        """Tests the _WriteSolutionProperties function."""
        file_writer = writers.VSSolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteSolutionProperties()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\tGlobalSection(SolutionProperties) = preSolution\r\n"
            b"\t\tHideSolutionNode = FALSE\r\n"
            b"\tEndGlobalSection\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProjects(self):
        """Tests the WriteProjects function."""
        solution_project = resources.VSSolutionProject("name", "file", "guid")

        file_writer = writers.VSSolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProjects([solution_project])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"")

    def testWriteConfigurationPlatforms(self):
        """Tests writing the solution and project configuration platforms."""
        solution_configurations = resources.VSConfigurations()
        for name, platform in (("VSDebug", "Win32"), ("Release", "Win32")):
            solution_configurations.Append(
                resources.VSSolutionConfiguration(name=name, platform=platform)
            )
        solution_projects = [resources.VSSolutionProject("test", "test", "abcd")]

        file_writer = writers.VSSolutionFileWriter()
        file_writer._file = io.BytesIO()

        file_writer._WriteSolutionConfigurationPlatforms(
            solution_configurations, solution_projects
        )
        file_writer._WriteProjectConfigurationPlatforms(
            solution_configurations, solution_projects
        )

        expected_output_data = (
            b"\tGlobalSection(SolutionConfigurationPlatforms) = preSolution\r\n"
            b"\t\tRelease|Win32 = Release|Win32\r\n"
            b"\t\tVSDebug|Win32 = VSDebug|Win32\r\n"
            b"\tEndGlobalSection\r\n"
            b"\tGlobalSection(ProjectConfigurationPlatforms) = postSolution\r\n"
            b"\t\t{ABCD}.Release|Win32.ActiveCfg = Release|Win32\r\n"
            b"\t\t{ABCD}.Release|Win32.Build.0 = Release|Win32\r\n"
            b"\t\t{ABCD}.VSDebug|Win32.ActiveCfg = VSDebug|Win32\r\n"
            b"\t\t{ABCD}.VSDebug|Win32.Build.0 = VSDebug|Win32\r\n"
            b"\tEndGlobalSection\r\n"
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)


class VS2008SolutionFileWriter(test_lib.BaseTestCase):
    """Visual Studio 2008 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        solution_configurations = resources.VSConfigurations()
        solution_configurations.names = ["Release"]
        solution_configurations.platforms = ["x86"]

        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2008SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(solution_configurations, [solution_project])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"Global\r\n"
            b"\tGlobalSection(SolutionProperties) = preSolution\r\n"
            b"\t\tHideSolutionNode = FALSE\r\n"
            b"\tEndGlobalSection\r\n"
            b"EndGlobal\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProject(self):
        """Tests the WriteProject function with dependencies."""
        solution_project = resources.VSSolutionProject("test", "test\\test", "abcd")
        solution_project.AddDependency("ef01")
        solution_project.AddDependency("")

        file_writer = writers.VS2008SolutionFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteProject(solution_project)

        expected_output_data = (
            b'Project("{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}") = "test", '
            b'"test\\test.vcproj", "{ABCD}"\r\n'
            b"\tProjectSection(ProjectDependencies) = postProject\r\n"
            b"\t\t{EF01} = {EF01}\r\n"
            b"\tEndProjectSection\r\n"
            b"EndProject\r\n"
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2008SolutionFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 10.00\r\n"
            b"# Visual C++ Express 2008\r\n"
        )
        self.assertEqual(file_writer._file.getvalue(), expected_output_data)


class VS2010SolutionFileWriter(test_lib.BaseTestCase):
    """Visual Studio 2010 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        solution_configurations = resources.VSConfigurations()
        solution_configurations.names = ["Release"]
        solution_configurations.platforms = ["x86"]

        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2010SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(solution_configurations, [solution_project])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"Global\r\n"
            b"\tGlobalSection(SolutionProperties) = preSolution\r\n"
            b"\t\tHideSolutionNode = FALSE\r\n"
            b"\tEndGlobalSection\r\n"
            b"EndGlobal\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2010SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 11.00\r\n"
            b"# Visual C++ Express 2010\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProject(self):
        """Tests the WriteProject function."""
        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2010SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProject(solution_project)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b'Project("{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}") = "name",'
            b' "filename.vcxproj", "{GUID}"\r\n'
            b"EndProject\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2012SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2012 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2012SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio Express 2012 for Windows Desktop\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteProject(self):
        """Tests the WriteProject function."""
        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2012SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProject(solution_project)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b'Project("{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}") = "name", '
            b'"filename.vcxproj", "{GUID}"\r\nEndProject\r\n'
        )
        self.assertEqual(output_data, expected_output_data)


class VS2013SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2013 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2013SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio Express 2013 for Windows Desktop\r\n"
            b"VisualStudioVersion = 12.0.21005.1\r\n"
            b"MinimumVisualStudioVersion = 10.0.40219.1\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2015SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2015 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2015SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio 14\r\n"
            b"VisualStudioVersion = 14.0.25420.1\r\n"
            b"MinimumVisualStudioVersion = 10.0.40219.1\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2017SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2017 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteExtensibilityGlobals(self):
        """Tests the _WriteExtensibilityGlobals function."""
        file_writer = writers.VS2017SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer._WriteExtensibilityGlobals()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"\tGlobalSection(ExtensibilityGlobals) = postSolution\r\n"
            b"\t\tSolutionGuid = {E41FC29C-7FE6-4F98-85AD-1ED968E86446}\r\n"
            b"\tEndGlobalSection\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        solution_configurations = resources.VSConfigurations()
        solution_configurations.names = ["Release"]
        solution_configurations.platforms = ["x86"]

        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2017SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(solution_configurations, [solution_project])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        # TODO: add ExtensibilityGlobals
        expected_output_data = (
            b"Global\r\n"
            b"\tGlobalSection(SolutionProperties) = preSolution\r\n"
            b"\t\tHideSolutionNode = FALSE\r\n"
            b"\tEndGlobalSection\r\n"
            b"EndGlobal\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2017SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio 15\r\n"
            b"VisualStudioVersion = 15.0.26730.10\r\n"
            b"MinimumVisualStudioVersion = 10.0.40219.1\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2019SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2019 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2019SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio Version 16\r\n"
            b"VisualStudioVersion = 16.0.33423.256\r\n"
            b"MinimumVisualStudioVersion = 10.0.40219.1\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2022SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2022 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2022SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()
        expected_output_data = (
            b"\xef\xbb\xbf\r\n"
            b"Microsoft Visual Studio Solution File, Format Version 12.00\r\n"
            b"# Visual Studio Version 17\r\n"
            b"VisualStudioVersion = 17.5.33516.290\r\n"
            b"MinimumVisualStudioVersion = 10.0.40219.1\r\n"
        )
        self.assertEqual(output_data, expected_output_data)


class VS2026SolutionFileWriterTest(test_lib.BaseTestCase):
    """Visual Studio 2026 solution file writer test."""

    # pylint: disable=protected-access

    def testWriteConfigurations(self):
        """Tests the WriteConfigurations function."""
        solution_configurations = resources.VSConfigurations()
        solution_configurations.names = ["Release"]
        solution_configurations.platforms = ["x86"]

        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2026SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteConfigurations(solution_configurations, [solution_project])

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        expected_output_data = (
            b"  <Configurations>\r\n"
            b'    <BuildType Name="Release" />\r\n'
            b'    <Platform Name="x86" />\r\n'
            b"  </Configurations>\r\n"
        )
        self.assertEqual(output_data, expected_output_data)

    def testWriteFooter(self):
        """Tests the WriteFooter function."""
        file_writer = writers.VS2026SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteFooter()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"</Solution>\r\n")

    def testWriteHeader(self):
        """Tests the WriteHeader function."""
        file_writer = writers.VS2026SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteHeader()

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(output_data, b"<Solution>\r\n")

    def testWriteProject(self):
        """Tests the WriteProject function."""
        solution_project = resources.VSSolutionProject("name", "filename", "guid")

        file_writer = writers.VS2026SolutionFileWriter()

        file_writer._file = io.BytesIO()

        file_writer.WriteProject(solution_project)

        file_writer._file.seek(0, os.SEEK_SET)
        output_data = file_writer._file.read()

        self.assertEqual(
            output_data, b'  <Project Path="filename.vcxproj" Id="guid" />\r\n'
        )

    def testWriteProjectWithoutIdentifier(self):
        """Tests the WriteProject function without a project identifier."""
        solution_project = resources.VSSolutionProject("test", "test\\test", "")

        file_writer = writers.VS2026SolutionFileWriter()
        file_writer._file = io.BytesIO()

        file_writer.WriteProject(solution_project)

        self.assertEqual(
            file_writer._file.getvalue(),
            b'  <Project Path="test\\test.vcxproj" />\r\n',
        )


if __name__ == "__main__":
    unittest.main()
