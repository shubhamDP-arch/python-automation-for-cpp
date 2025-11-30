# 🚀 C++ Project Scaffolding Tool

A command-line utility that automatically generates boilerplate C++ project structures with a clean, standardized layout. Jump-start your C++ projects without repetitive setup!

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Generated Project Structure](#generated-project-structure)
- [Building Your Project](#building-your-project)
- [Advanced Options](#advanced-options)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- 📁 **Standardized Structure** - Professional folder organization (src/, include/, tests/, etc.)
- ⚙️ **Build System** - Auto-generated CMakeLists.txt or Makefile
- 📝 **Starter Code** - Template files for main.cpp, headers, and unit tests
- 🔧 **Configurable** - Customize namespace, test framework, and build system
- ⚡ **Instant Setup** - Create complete projects with a single command
- 🧪 **Test Ready** - Pre-configured for Google Test or Catch2
- 🎯 **Best Practices** - C++17 standard, proper compiler flags, header guards

## 🔧 Prerequisites

**Required:**
- Python 3.6 or higher
- A C++ compiler (GCC, Clang, or MSVC)

**Optional (for building projects):**
- CMake 3.14+ (if using CMake build system)
- Google Test or Catch2 (for unit tests)
- Make (for Makefile builds)

## 📥 Installation

### Option 1: Direct Download

1. Download the `cpp_scaffold.py` script
2. Make it executable:
   ```bash
   chmod +x cpp_scaffold.py
   ```
3. Optionally, move to a directory in your PATH:
   ```bash
   sudo mv cpp_scaffold.py /usr/local/bin/cpp-scaffold
   ```

### Option 2: Clone Repository

```bash
git clone https://github.com/yourusername/cpp-scaffold.git
cd cpp-scaffold
chmod +x cpp_scaffold.py
```

## 🚀 Quick Start

Create your first project in 30 seconds:

```bash
# Generate a new project
python cpp_scaffold.py MyAwesomeProject

# Navigate to it
cd MyAwesomeProject

# Build and run
mkdir -p build && cd build
cmake ..
make
./MyAwesomeProject
```

You should see: `Welcome to MyAwesomeProject!`

## 📖 Usage

### Basic Syntax

```bash
python cpp_scaffold.py <project_name> [OPTIONS]
```

### Command-Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `project_name` | - | **Required.** Name of your project | - |
| `--namespace` | `-n` | C++ namespace for the project | Project name |
| `--test-framework` | `-t` | Unit test framework (`gtest` or `catch2`) | `gtest` |
| `--no-cmake` | - | Use Makefile instead of CMake | CMake |

### Examples

```bash
# Basic project with defaults
python cpp_scaffold.py GameEngine

# Custom namespace
python cpp_scaffold.py GameEngine --namespace ge

# Using Catch2 for testing
python cpp_scaffold.py WebServer --test-framework catch2

# Makefile-based build system
python cpp_scaffold.py MathLib --no-cmake

# All options combined
python cpp_scaffold.py DataProcessor -n dp -t catch2 --no-cmake
```

## 📁 Generated Project Structure

```
MyProject/
├── src/                    # Source files (.cpp)
│   ├── main.cpp           # Entry point
│   └── myproject.cpp      # Implementation
├── include/                # Header files (.h)
│   └── myproject.h        # Public interface
├── tests/                  # Unit tests
│   ├── test_main.cpp      # Test suite
│   └── CMakeLists.txt     # Test configuration
├── build/                  # Build artifacts (created during build)
├── scripts/                # Utility scripts
│   └── build.sh           # Build automation
├── docs/                   # Documentation
├── lib/                    # External libraries
├── CMakeLists.txt         # Root build configuration
├── README.md              # Project documentation
└── .gitignore             # Git ignore rules
```

## 🔨 Building Your Project

### Using CMake (Default)

```bash
cd MyProject

# Create build directory
mkdir -p build && cd build

# Configure
cmake ..

# Build
make

# Run
./MyProject
```

Or use the build script:

```bash
./scripts/build.sh
```

### Using Makefile

```bash
cd MyProject

# Build
make

# Run
./build/MyProject

# Clean
make clean
```

### Running Tests

```bash
# With CMake
cd build
ctest

# Or run directly
./tests/run_tests
```

## 🎨 Advanced Options

### Customizing the Generated Code

After generation, you can modify:

1. **Compiler Flags** - Edit `CMakeLists.txt` or `Makefile`
2. **Dependencies** - Add to `CMakeLists.txt` or `lib/` directory
3. **Source Files** - Add more .cpp files to `src/`
4. **Headers** - Add more .h files to `include/`
5. **Tests** - Expand `tests/test_main.cpp`

### Namespace Best Practices

Choose short, lowercase namespaces:

```bash
# Good
python cpp_scaffold.py AudioEngine --namespace audio

# Avoid
python cpp_scaffold.py AudioEngine --namespace AudioEngineNamespace
```

### Integrating External Libraries

**CMake approach:**
```cmake
# In CMakeLists.txt
find_package(Boost REQUIRED)
target_link_libraries(MyProject ${Boost_LIBRARIES})
```

**Manual approach:**
1. Place library in `lib/` directory
2. Update include paths in build configuration
3. Link against library

## 💡 Examples

### Example 1: Game Development Project

```bash
python cpp_scaffold.py RoguelikeGame --namespace rogue
cd RoguelikeGame

# Add game loop to src/main.cpp
# Add entity classes to src/
# Build and run
./scripts/build.sh
```

### Example 2: Scientific Computing Library

```bash
python cpp_scaffold.py NumericalMethods --namespace nm --test-framework catch2
cd NumericalMethods

# Implement algorithms in src/
# Add comprehensive tests in tests/
# Build with optimizations
mkdir -p build && cd build
cmake -DCMAKE_BUILD_TYPE=Release ..
make
```

### Example 3: Embedded Systems Project

```bash
python cpp_scaffold.py EmbeddedController --no-cmake -n ec
cd EmbeddedController

# Modify Makefile for cross-compilation
# Add hardware-specific code
make
```

## 🐛 Troubleshooting

### "Directory already exists"

```bash
# Error: Directory 'MyProject' already exists!
rm -rf MyProject  # Remove old directory
python cpp_scaffold.py MyProject  # Try again
```

### CMake Not Found

```bash
# Install CMake
# Ubuntu/Debian:
sudo apt-get install cmake

# macOS:
brew install cmake

# Or use Makefile mode:
python cpp_scaffold.py MyProject --no-cmake
```

### Google Test Not Found

```bash
# Install Google Test
# Ubuntu/Debian:
sudo apt-get install libgtest-dev

# macOS:
brew install googletest

# Or use system-wide installation in CMakeLists.txt
```

### Permission Denied on build.sh

```bash
chmod +x scripts/build.sh
./scripts/build.sh
```

### Compilation Errors

Check:
1. C++ compiler is installed: `g++ --version` or `clang++ --version`
2. C++17 support is available
3. All source files are in correct directories
4. Include paths are properly set

## 🎯 Why Use This Tool?

- **Save Time** - No more manually creating directories and files
- **Consistency** - Every project follows the same structure
- **Best Practices** - Built-in industry standards
- **Flexibility** - Easily customizable for your needs
- **Learning** - Great for students learning C++ project organization

## 🤝 Contributing

Found a bug or want to add features? Contributions are welcome!

## 📄 License

MIT License - Free to use for any purpose.

## 📞 Support

- Issues: Create an issue on GitHub
- Questions: Check the troubleshooting section
- Documentation: Read the generated README.md in each project

---

**Happy Coding!** 🎉

Start your next C++ project in seconds with this scaffolding tool!