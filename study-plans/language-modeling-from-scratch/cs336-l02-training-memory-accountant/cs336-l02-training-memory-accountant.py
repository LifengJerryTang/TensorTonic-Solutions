import math

def memory_accountant(
    param_shapes: list[list[int]], param_bytes_per_element: int,
    grad_bytes_per_element: int, activation_shapes: list[list[int]],
    activation_bytes_per_element: int, optimizer: str,
    optimizer_bytes_per_element: int,
) -> dict:
    """
    Returns integer byte counts for parameters, gradients, activations, optimizer_state, and total.
    """

    state_count = 0

    if optimizer == "adam":
        state_count = 2

    if optimizer == "adagrad":
        state_count = 1

    para_mem = 0
    grad_mem = 0
    opti_mem = 0

    for shape in param_shapes:
        shape_prod = math.prod(shape)
        para_mem += shape_prod * param_bytes_per_element
        grad_mem += shape_prod * grad_bytes_per_element
        opti_mem += shape_prod * state_count * optimizer_bytes_per_element

    acti_mem = 0
    
    for shape in activation_shapes:
        acti_mem += math.prod(shape) * activation_bytes_per_element

    total_mem = para_mem + grad_mem + opti_mem + acti_mem

    return {"parameters":para_mem,"gradients":grad_mem,"activations":acti_mem,"optimizer_state":opti_mem,"total":total_mem}
