def page_size(requested):
    if requested is None:
        return 20
    else:
        if requested < 0:
            raise ValueError("negative page size")
        else:
            result = requested
            return result
