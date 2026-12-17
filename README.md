[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://GitHub.com/Naereen/StrapDown.js/graphs/commit-activity)
[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![DOI](https://zenodo.org/badge/DOI/XX.XXXX/zenodo.XXXXXXX.svg)](https://doi.org/XX.XXXX/zenodo.XXXXXXXX)
[![Documentation Status](https://app.readthedocs.org/projects/xnetcdf/badge/?version=latest)](https://xnetcdf.readthedocs.io/en/latest/?badge=latest)
[![Test](https://github.com/NCAS-CMS/xnetcdf/actions/workflows/pytest.yml/badge.svg)](https://github.com/NCAS-CMS/xnetcdf/actions/workflows/pytest.yml)
[![codecov](https://codecov.io/gh/NCAS-CMS/xnetcdf/graph/badge.svg?token=3In5JuzeGK)](https://codecov.io/gh/NCAS-CMS/xnetcdf)
[![Anaconda-Server Badge](https://anaconda.org/conda-forge/xnetcdf/badges/version.svg)](https://anaconda.org/conda-forge/xnetcdf)


# xnetcdf

## [Read the documentation](https://xnetcdf.readthedocs.io)

### Overview

`xnetcdf` is a Python open source library for representing datasets,
in a variety of formats and accessed through diverse Python backends,
with a common netCDF view.

A dataset format can be one of many formats that can be logically
mapped to the [netCDF Enhanced Data
Model](https://docs.unidata.ucar.edu/netcdf-c/current/netcdf_data_model.html).

A dataset is mapped to an `xnetcdf.Dataset` object, which contains
netCDF groups (`xnetcdf.Group` objects), netCDF dimensions
(`xnetcdf.Dimension` objects), netCDF variables (`xnetcdf.Variable`
objects), and attributes. A variable is associated with dimensions and
may contain attributes; and a group may contain sub-groups,
dimensions, variables, and attributes.

![Pseudo Class Diagram for xnetcdf](docs/source/_figs/xnetcdf-stack.svg)

### Backends

`xnetcdf` has no native capability for directly opening a dataset,
rather external backend libraries are relied on to read the dataset
which can then be mapped to the common netCDF view.

`xnetcdf` supports the following backends for giving access to a
dataset:

- `pyfive`
- `zarr`
- `umfive`
- `netCDF4`
- `scipy`
- `grfive`
- `xarray`
- `h5py`

By default, `xnetcdf` will attempt to open a dataset with each of
these backends in turn, in the order given above, returning the
`xnetcdf.Dataset` object from the first successful read.

.. note:: It is not a problem , in general, if a backend library is
          not :ref:`installed <Installation>` -- it just restricts the
          the pool of backends that are available for reading a
          dataset.

### Dataset formats

Supported dataset formats that can be read by at least one of the
supported backends (shown in brackets) are:

- [netCDF-4](https://docs.unidata.ucar.edu/nug/current/netcdf_introduction.html)
  (`pyfive`, `zarr`, `netCDF4`, `h5py`, `xarray`)
- [netCDF-3](https://docs.unidata.ucar.edu/nug/current/netcdf_introduction.html)
  (`netCDF4`, `scipy`)
- [Zarr v3](https://zarr-specs.readthedocs.io/en/latest/specs.html)
  (`zarr`, `xarray`)
- [Zarr v2](https://zarr-specs.readthedocs.io/en/latest/v2/v2.0.html)
  (`zarr`, `netCDF4`, `xarray`)
- [UK Met Office PP](https://artefacts.ceda.ac.uk/badc_datadocs/um/umdp_F3-UMDPF3.pdf)
  (`umfive`)
- [UK Met Office fields file](https://artefacts.ceda.ac.uk/badc_datadocs/um/umdp_F3-UMDPF3.pdf)
  (`umfive`)
- [GRIB](https://library.wmo.int/idurl/4/35625) (`grfive`)
- [Icechunk](https://icechunk.io/en/stable/reference/spec-v2-1)
  (`zarr`, `xarray`)
- [Kerchunk](https://fsspec.github.io/kerchunk) (`zarr`, `xarray`)

### Dataset definitions

A dataset can be passed to `xnetcdf.Dataset` with one of the following
dataset definitions:

- A string-like path name to the dataset (such as `str` or
  `pathlib.Path` instance).

- A file-like object that accesses the dataset (such as
  `io.BufferedReader` or the result of an `fsspec` file system open)

- A directory-like object that accesses the dataset (such as
  `fsspec.mapping.FSMap`)

- Any of the following allowed backend objects that accesses the
  dataset: `pyfive.File`, `zarr.Group`, `umfive.File`,
  `netCDF4.Dataset`, `scipy.io.netcdf_file`, `grfive.File`,
  `xarray.Dataset`, `xarray.DataTree`, and `h5py.File`

- Any object ``x`` that accesses the dataset and has the same API as
  one of the allowed backend objects. In pratice, this means any
  object ``x`` for which ``isinstance(x, <backend-object>)`` is `True`
  for any ``<backend-object>`` from the selection of allowed backend
  objects. For instance, if you have created a library called
  ``my_pyfive`` for which ``my_pyfive.File`` is (registered as) a
  subclass of `pyfive.File`, then ``my_pyfive.File`` instances can be
  passed to `xnetcdf.Dataset`.

### A simple example

An example of how to use `xnetcdf` to open a dataset and inspect its
contents:

```python
>>> import xnetcdf
>>> nc = xnetcdf.Dataset('path/to/your/dataset')  # Open the dataset
>>> print(nc)  # Inspect the dataset contents
path/to/your/dataset: <xnetcdf.Dataset: /, 3 dimensions, 6 variables, 0 groups>
    Dimensions:
        lat: <xnetcdf.Dimension: /lat, size=5>
        bounds2: <xnetcdf.Dimension: /bounds2, size=2>
        lon: <xnetcdf.Dimension: /lon, size=8>
    Variables:
        lat_bnds: <xnetcdf.Variable: /lat_bnds, shape=(5, 2), dimensions=(/lat, /bounds2)>
        lat: <xnetcdf.Variable: /lat, shape=(5,), dimensions=(/lat,)>
        lon_bnds: <xnetcdf.Variable: /lon_bnds, shape=(8, 2), dimensions=(/lon, /bounds2)>
        lon: <xnetcdf.Variable: /lon, shape=(8,), dimensions=(/lon,)>
        time: <xnetcdf.Variable: /time, shape=(), dimensions=()>
        q: <xnetcdf.Variable: /q, shape=(5, 8), dimensions=(/lat, /lon)>
>>> nc['lat'].attrs  # Get a variable's attributes
{'bounds': 'lat_bnds',
 'standard_name': 'latitude',
 'units': 'degrees_north'}
>>> nc['lat'][...]  # Get a variable's data array
array([-75., -45.,   0.,  45.,  75.])
```

The dataset is presented in terms of netCDF groups, dimensions and
variables (there is only the root group in this example), which can
contain attributes and data arrays.

See the
[documentation](https://xnetcdf.readthedocs.io/en/latest/quickstart/)
for more information and examples.

## Dependencies

`xnetcdf` is tested against Python versions 3.11 to 3.15. It may also
work with other Python versions.

The only library needed to import `xnetcdf`, besides Python, is
`numpy` (version 2.0.0 or later). Each of the backend libraries
`pyfive`, `zarr`, `umfive`, `netCDF4`, `scipy`, `grfive`, `xarray`,
and `h5py` is only imported when that backend is used to read a
dataset, so it is not a problem, in general, if a backend library is
not importable it just reduces the size of the pool of backends that
are available for reading a dataset.

Nonetheless, installing `xnetcdf` also installs all of the backend
libraries, so that any supported format can be read without further
steps. `xnetcdf` can be installed using ``pip`` using the command:

## Installation

xnetcdf can be installed using `pip` using the command:

``` shell
$ pip install xnetcdf
```

`conda` packages, which also install all of the backend libraries, are
also available from conda-forge:

``` shell
$ conda install -c conda-forge xnetcdf
```
To install from source in your home directory use:

``` shell
$ pip install --user ./xnetcdf
```
The library can also be imported directly from the `xnetcdf` source
root directory:

``` shell
$ pip install -e .
```

### Conda-forge feedstock

Package repository [conda-forge
feedstock](https://github.com/conda-forge/xnetcdf-feedstock).

## Contributing

See the [Contributing
page](https://xnetcdf.readthedocs.io/en/latest/contributing/) of the
documentation for details.

## Development

### Testing

Run the `pytest` test suite:

``` shell
$ cd xnetcdf
$ pytest
```

Test coverage is measured with [Codecov](https://app.codecov.io/gh/NCAS-CMS/xnetcdf).

### Documentation

Build the documentation with `sphinx`:

``` console
$ cd xnetcdf/docs
$ make html
```

View the documentation locally at `xnetcdf/docs/build/html/index.html`.
