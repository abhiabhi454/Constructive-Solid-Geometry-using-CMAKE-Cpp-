#include "AbsOperation.hpp"

#include <utility>

namespace implicit
{
    AbsOperation::AbsOperation(ImplicitGeometryPtr operand1, ImplicitGeometryPtr operand2)
        : operand1_(std::move(operand1)), operand2_(std::move(operand2))
    {
    }
} // namespace implicit
