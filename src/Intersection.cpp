#include "Intersection.hpp"

#include <utility>

namespace implicit
{
    Intersection::Intersection(ImplicitGeometryPtr operand1, ImplicitGeometryPtr operand2)
        : AbsOperation(std::move(operand1), std::move(operand2))
    {
    }

    bool Intersection::inside(double x, double y) const
    {
        return operand1_->inside(x, y) && operand2_->inside(x, y);
    }
} // namespace implicit
