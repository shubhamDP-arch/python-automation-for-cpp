#!/usr/bin/env python3
"""
C++ Project Scaffolding Tool
Automatically generates standardized C++ project structures
"""

import os
import sys
import argparse
from pathlib import Path
from typing import Dict, List


class CppProjectScaffold:
    """Generator for C++ project boilerplate"""
    
    def __init__(self, project_name: str, namespace: str = None, 
                 test_framework: str = "gtest", use_cmake: bool = True):
        self.project_name = project_name
        self.namespace = namespace or project_name.replace("-", "_").replace(" ", "_")
        self.test_framework = test_framework
        self.use_cmake = use_cmake
        self.project_root = Path(project_name)
        
    def create_structure(self):
        """Create the complete project structure"""
        print(f"🚀 Creating C++ project: {self.project_name}")
        
        # Create directory structure
        dirs = [
            "src",
            "include",
            "tests",
            "build",
            "scripts",
            "docs",
            "lib",
        ]
        
        for d in dirs:
            (self.project_root / d).mkdir(parents=True, exist_ok=True)
        
        # Generate files
        self._create_main_cpp()
        self._create_header_file()
        self._create_test_file()
        self._create_readme()
        self._create_gitignore()
        
        if self.use_cmake:
            self._create_cmake_files()
        else:
            self._create_makefile()
        
        self._create_build_script()
        
        print(f"✅ Project '{self.project_name}' created successfully!")
        print(f"📂 Location: {self.project_root.absolute()}")
        print(f"\n🔨 Next steps:")
        print(f"   cd {self.project_name}")
        if self.use_cmake:
            print(f"   mkdir -p build && cd build")
            print(f"   cmake ..")
            print(f"   make")
        else:
            print(f"   make")
        
    def _create_main_cpp(self):
        """Generate main.cpp starter file"""
        content = f'''#include <iostream>
#include "{self.namespace}.h"

int main(int argc, char* argv[]) {{
    std::cout << "Welcome to {self.project_name}!" << std::endl;
    
    {self.namespace}::greet();
    
    return 0;
}}
'''
        self._write_file("src/main.cpp", content)
    
    def _create_header_file(self):
        """Generate header file template"""
        guard = f"{self.namespace.upper()}_H"
        content = f'''#ifndef {guard}
#define {guard}

#include <string>

namespace {self.namespace} {{

/**
 * @brief Sample greeting function
 */
void greet();

/**
 * @brief Sample class template
 */
class Example {{
public:
    Example(const std::string& name);
    void display() const;
    
private:
    std::string m_name;
}};

}} // namespace {self.namespace}

#endif // {guard}
'''
        self._write_file(f"include/{self.namespace}.h", content)
        
        # Create corresponding implementation
        impl_content = f'''#include "{self.namespace}.h"
#include <iostream>

namespace {self.namespace} {{

void greet() {{
    std::cout << "Hello from {self.namespace}!" << std::endl;
}}

Example::Example(const std::string& name) : m_name(name) {{}}

void Example::display() const {{
    std::cout << "Example: " << m_name << std::endl;
}}

}} // namespace {self.namespace}
'''
        self._write_file(f"src/{self.namespace}.cpp", impl_content)
    
    def _create_test_file(self):
        """Generate unit test template"""
        if self.test_framework == "gtest":
            content = f'''#include <gtest/gtest.h>
#include "{self.namespace}.h"

namespace {self.namespace} {{
namespace test {{

TEST(ExampleTest, BasicTest) {{
    Example ex("test");
    EXPECT_NO_THROW(ex.display());
}}

TEST(ExampleTest, GreetTest) {{
    EXPECT_NO_THROW(greet());
}}

}} // namespace test
}} // namespace {self.namespace}

int main(int argc, char **argv) {{
    ::testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}}
'''
        else:  # catch2
            content = f'''#define CATCH_CONFIG_MAIN
#include <catch2/catch.hpp>
#include "{self.namespace}.h"

TEST_CASE("Example tests", "[example]") {{
    SECTION("Basic functionality") {{
        {self.namespace}::Example ex("test");
        REQUIRE_NOTHROW(ex.display());
    }}
    
    SECTION("Greet function") {{
        REQUIRE_NOTHROW({self.namespace}::greet());
    }}
}}
'''
        self._write_file("tests/test_main.cpp", content)
    
    def _create_cmake_files(self):
        """Generate CMakeLists.txt files"""
        root_cmake = f'''cmake_minimum_required(VERSION 3.14)
project({self.project_name} VERSION 1.0.0 LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Compiler flags
set(CMAKE_CXX_FLAGS "${{CMAKE_CXX_FLAGS}} -Wall -Wextra -Wpedantic")
set(CMAKE_CXX_FLAGS_DEBUG "-g -O0")
set(CMAKE_CXX_FLAGS_RELEASE "-O3 -DNDEBUG")

# Include directories
include_directories(include)

# Source files
set(SOURCES
    src/main.cpp
    src/{self.namespace}.cpp
)

# Main executable
add_executable({self.project_name} ${{SOURCES}})

# Enable testing
enable_testing()
add_subdirectory(tests)

# Installation
install(TARGETS {self.project_name} DESTINATION bin)
install(DIRECTORY include/ DESTINATION include)
'''
        self._write_file("CMakeLists.txt", root_cmake)
        
        # Tests CMakeLists.txt
        test_cmake = f'''# Test configuration
find_package(GTest REQUIRED)
include_directories(${{GTEST_INCLUDE_DIRS}})

set(TEST_SOURCES
    test_main.cpp
    ..\\src/{self.namespace}.cpp
)

add_executable(run_tests ${{TEST_SOURCES}})
target_link_libraries(run_tests ${{GTEST_LIBRARIES}} pthread)

add_test(NAME AllTests COMMAND run_tests)
'''
        self._write_file("tests/CMakeLists.txt", test_cmake)
    
    def _create_makefile(self):
        """Generate Makefile for non-CMake builds"""
        content = f'''CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -Wpedantic -Iinclude
LDFLAGS = 

SRC_DIR = src
BUILD_DIR = build
TARGET = $(BUILD_DIR)/{self.project_name}

SOURCES = $(wildcard $(SRC_DIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRC_DIR)/%.cpp=$(BUILD_DIR)/%.o)

.PHONY: all clean test

all: $(TARGET)

$(TARGET): $(OBJECTS)
\t@mkdir -p $(BUILD_DIR)
\t$(CXX) $(OBJECTS) -o $@ $(LDFLAGS)
\t@echo "✅ Build complete: $(TARGET)"

$(BUILD_DIR)/%.o: $(SRC_DIR)/%.cpp
\t@mkdir -p $(BUILD_DIR)
\t$(CXX) $(CXXFLAGS) -c $< -o $@

clean:
\trm -rf $(BUILD_DIR)

test:
\t@echo "Running tests..."
\t$(MAKE) -C tests

run: $(TARGET)
\t./$(TARGET)
'''
        self._write_file("Makefile", content)
    
    def _create_build_script(self):
        """Generate build automation script"""
        content = f'''#!/bin/bash
# Build script for {self.project_name}

set -e

echo "🔨 Building {self.project_name}..."

if [ "$1" == "clean" ]; then
    echo "🧹 Cleaning build artifacts..."
    rm -rf build/
    echo "✅ Clean complete"
    exit 0
fi

mkdir -p build
cd build

{"cmake .." if self.use_cmake else "cd .. && make"}
{"make" if self.use_cmake else ""}

echo "✅ Build complete!"
echo "Run with: ./build/{self.project_name}"
'''
        script_path = self.project_root / "scripts" / "build.sh"
        self._write_file(script_path, content)
        script_path.chmod(0o755)
    
    def _create_readme(self):
        """Generate README.md"""
        content = f'''# {self.project_name}

A C++ project generated with the C++ Project Scaffolding Tool.

## 📁 Project Structure

```
{self.project_name}/
├── src/              # Source files
├── include/          # Header files
├── tests/            # Unit tests
├── build/            # Build artifacts (generated)
├── scripts/          # Build and utility scripts
├── docs/             # Documentation
└── lib/              # External libraries
```

## 🔨 Building

### Using {"CMake" if self.use_cmake else "Make"}

```bash
{"mkdir -p build && cd build" if self.use_cmake else "make"}
{"cmake .." if self.use_cmake else ""}
{"make" if self.use_cmake else ""}
```

Or use the build script:

```bash
./scripts/build.sh
```

## 🧪 Testing

```bash
cd build
ctest
```

## 🚀 Running

```bash
./build/{self.project_name}
```

## 📝 License

MIT License - feel free to use this project as a template.
'''
        self._write_file("README.md", content)
    
    def _create_gitignore(self):
        """Generate .gitignore"""
        content = '''# Build artifacts
build/
*.o
*.a
*.so
*.dylib
*.exe

# IDE files
.vscode/
.idea/
*.swp
*.swo
*~

# CMake
CMakeCache.txt
CMakeFiles/
cmake_install.cmake
Makefile

# Testing
Testing/
CTestTestfile.cmake

# OS files
.DS_Store
Thumbs.db
'''
        self._write_file(".gitignore", content)
    
    def _write_file(self, path: str, content: str):
        """Helper to write file with proper path handling"""
        file_path = self.project_root / path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, 'w') as f:
            f.write(content)


def main():
    parser = argparse.ArgumentParser(
        description="🚀 C++ Project Scaffolding Tool - Generate standardized C++ projects"
    )
    parser.add_argument("project_name", help="Name of the project to create")
    parser.add_argument("--namespace", "-n", help="C++ namespace (defaults to project name)")
    parser.add_argument("--test-framework", "-t", choices=["gtest", "catch2"], 
                       default="gtest", help="Unit test framework (default: gtest)")
    parser.add_argument("--no-cmake", action="store_true", 
                       help="Use Makefile instead of CMake")
    
    args = parser.parse_args()
    
    # Check if project directory already exists
    if Path(args.project_name).exists():
        print(f"❌ Error: Directory '{args.project_name}' already exists!")
        sys.exit(1)
    
    # Create the project
    scaffold = CppProjectScaffold(
        project_name=args.project_name,
        namespace=args.namespace,
        test_framework=args.test_framework,
        use_cmake=not args.no_cmake
    )
    
    scaffold.create_structure()


if __name__ == "__main__":
    main()