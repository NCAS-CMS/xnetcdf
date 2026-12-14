"""Utilities for the `grfive` backend."""

from .utils_general import get_dataset_name_and_protocol, get_library


def grfive_read(dataset, options):
    """Read a dataset with `grfive`.

    .. versionadded:: NEXTVERSION

    :Parameters:

        dataset:
            The definition of the dataset to be read. One of:

            * string-like (such as `str` or `pathlib.Path`)
            * file-like (such as `io.BufferedReader` or the result
                         of an `fsspec` file system open)
            * `grfive.File`

             An exception is raised if the *dataset* can't be
             interpreted.

        options: `dict`
            The ``grfive_options`` of `xnetcdf.Dataset`, which are
            passed unchanged as keyword arguments to `grfive.File`.

    :Returns:

        (`grfive.File`, `dict`, library)
            The opened dataset, the dataset's global attributes, and
            the `grfive` library itself.

    """
    import grfive

    dataset_name = ""
    protocol = -1

    if isinstance(dataset, grfive.File):
        nc = dataset
        library = get_library(dataset)
        dataset_name = dataset.filename
        owns_accessor = False

        if not dataset_name:
            dataset_name = "<grfive-like>"

    else:
        options = options.copy()
        mode = options.pop("mode", "r")
        if mode != "r":
            raise ValueError(f"Can't set mode={mode!r} in grfive_options")

        dataset, dataset_name, protocol = get_dataset_name_and_protocol(
            dataset
        )
        nc = grfive.File(dataset, mode="r", **options)

        library = grfive
        owns_accessor = True

    return {
        "dataset_name": dataset_name,
        "protocol": protocol,
        "nc": nc,
        "attrs": nc.attrs,
        "backend_api": "pyfive",
        "library": library,
        "owns_accessor": owns_accessor,
    }
