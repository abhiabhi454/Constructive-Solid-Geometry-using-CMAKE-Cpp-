#include "Difference.hpp"

#include <utility>

namespace implicit
{
    Difference::Difference(ImplicitGeometryPtr operand1, ImplicitGeometryPtr operand2)
        : AbsOperation(std::move(operand1), std::move(operand2))
    {
    }

    bool Difference::inside(double x, double y) const
    {
        return operand1_->inside(x, y) && !operand2_->inside(x, y);
    }
} // namespace implicit
