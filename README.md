# Constructive Solid Geometry in C++

A small C++17 library for 2D implicit geometry. Primitive shapes are combined with boolean operations into CSG trees.

[![CI](https://github.com/abhiabhi454/Constructive-Solid-Geometry-using-CMAKE-Cpp-/actions/workflows/ci.yml/badge.svg)](https://github.com/abhiabhi454/Constructive-Solid-Geometry-using-CMAKE-Cpp-/actions/workflows/ci.yml)

## What it does

In **implicit geometry** a shape is not stored as a mesh. It is defined by a function that tells, for any point `(x, y)`, whether the point is inside the domain. **Constructive Solid Geometry (CSG)** builds complex domains by combining simple primitives (circles, rectangles) with boolean operations (union, intersection, difference) in a tree. This kind of point-membership query is what immersed-boundary and finite-cell methods use to integrate over non-mesh-conforming geometries.

Every object in this library answers one question: `bool inside(double x, double y) const`.

## Design

The classes follow the **Composite pattern**. Primitives and boolean operations share the same abstract interface, so an operation can take any geometry as an operand, including another operation. Operands are held as `std::shared_ptr`.

```mermaid
classDiagram
    class AbsImplicitGeometry {
        <<abstract>>
        +inside(x, y) bool
    }
    class AbsOperation {
        <<abstract>>
        #operand1_ : ImplicitGeometryPtr
        #operand2_ : ImplicitGeometryPtr
    }
    class Circle {
        -x_, y_, r_
        +inside(x, y) bool
    }
    class Rectangle {
        -x1_, x2_, y1_, y2_
        +inside(x, y) bool
    }
    class Union {
        +inside(x, y) bool
    }
    class Intersection {
        +inside(x, y) bool
    }
    class Difference {
        +inside(x, y) bool
    }

    AbsImplicitGeometry <|-- Circle
    AbsImplicitGeometry <|-- Rectangle
    AbsImplicitGeometry <|-- AbsOperation
    AbsOperation <|-- Union
    AbsOperation <|-- Intersection
    AbsOperation <|-- Difference
    AbsOperation o-- "2" AbsImplicitGeometry : operands
```

| Class | `inside(x, y)` is true when |
|---|---|
| `Circle(cx, cy, r)` | `(x-cx)² + (y-cy)² <= r²` |
| `Rectangle(x1, y1, x2, y2)` | `x1 <= x <= x2` and `y1 <= y <= y2` |
| `Union(a, b)` | `a` **or** `b` |
| `Intersection(a, b)` | `a` **and** `b` |
| `Difference(a, b)` | `a` **and not** `b` |

## Usage

```cpp
#include "Circle.hpp"
#include "Rectangle.hpp"
#include "Union.hpp"
#include "Intersection.hpp"
#include "Difference.hpp"
#include <memory>

using namespace implicit;

auto disk    = std::make_shared<Circle>(0.0, 0.0, 1.06);
auto square  = std::make_shared<Rectangle>(-1.0, -1.0, 1.0, 1.0);   // (x1, y1, x2, y2)
auto bar     = std::make_shared<Rectangle>(-0.1, -1.5, 0.1, 1.5);
auto hole    = std::make_shared<Circle>(0.0, 0.0, 0.65);

ImplicitGeometryPtr shape = std::make_shared<Difference>(
    std::make_shared<Union>(std::make_shared<Intersection>(disk, square), bar),
    hole);

bool a = shape->inside(0.0, 0.0);   // false: inside the hole
bool b = shape->inside(0.0, 1.0);   // true:  on the ring
```

This is the shape built in [`src/main.cpp`](src/main.cpp). The demo prints the three point queries above and then renders the shape as ASCII art on a 100 × 60 grid.

![CSG demo](docs/figures/csg_demo.png)

*The `csg_demo` ASCII output (window x ∈ [-1, 1], y ∈ [-1.6, 1.6]) shown as an image. Blue cells are grid points where `inside()` returned true. The dashed outlines show the four primitives for reference. Plot script: [`docs/figures/plot_csg_demo.py`](docs/figures/plot_csg_demo.py).*

## Build and test

Requirements: CMake 3.14 or newer and a C++17 compiler. CI runs on GCC (Ubuntu) and MSVC (Windows).

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
```

Run the demo with `./build/csg_demo` on Linux, or `build\Release\csg_demo.exe` with the Visual Studio generator.

### Tests

The tests use [Catch2](https://github.com/catchorg/Catch2) v2.5.0. It is vendored as a single header. The suite has **6 test cases with 66 assertions**:

| Test case | Checks |
|---|---|
| `AbsImplicitGeometry_test` | The interface can be implemented, and `inside` is callable through a `const` reference |
| `Circle_test` | Points just inside and just outside (±1e-8) the boundary in 8 directions |
| `Rectangle_test` | Points just inside and just outside all four edges |
| `Union_test`, `Intersection_test`, `Difference_test` | Two overlapping unit circles, sampled along the x-axis and above/below the overlap |

Local result (MSVC 19.44, Windows): `All tests passed (66 assertions in 6 test cases)`.

## Repository layout

```
.
├── CMakeLists.txt
├── include/                  # public headers (namespace implicit)
│   ├── AbsImplicitGeometry.hpp
│   ├── AbsOperation.hpp
│   ├── Circle.hpp
│   ├── Rectangle.hpp
│   ├── Union.hpp
│   ├── Intersection.hpp
│   └── Difference.hpp
├── src/
│   ├── AbsOperation.cpp, Circle.cpp, Rectangle.cpp,
│   │   Union.cpp, Intersection.cpp, Difference.cpp
│   └── main.cpp              # csg_demo: point queries + ASCII rendering
├── tests/                    # Catch2 unit tests
├── third_party/catch2/       # catch.hpp (Boost Software License 1.0)
├── docs/figures/             # demo figure and plot script
└── .github/workflows/ci.yml  # build + ctest on Ubuntu/GCC and Windows/MSVC
```

> **Note on history:** the first upload of this repository contained the headers, tests and demo but not the `src/*.cpp` implementation files, so it did not build. These files were re-added later. Each is a few lines long and is fixed by the headers and the unit tests (e.g. `Circle::inside` is (x − cx)² + (y − cy)² ≤ r²).

## Possible extensions

- Return a signed distance instead of a boolean, so smooth blending and distance-based queries become possible.
- Add more primitives (ellipse, polygon, half-space) and affine transforms (translate, rotate, scale).
- Use `inside()` for adaptive quadtree refinement near the boundary, and export the result to VTK for ParaView.
- Extend the interface to 3D.

## License

MIT, see [LICENSE](LICENSE). The vendored `third_party/catch2/catch.hpp` is © Two Blue Cubes Ltd. and is distributed under the [Boost Software License 1.0](https://www.boost.org/LICENSE_1_0.txt).
