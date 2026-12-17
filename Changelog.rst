Version 0.4.0
-------------

**2026-12-17**

* Include Icechunk as a dataset format
  (https://github.com/NCAS-CMS/xnetcdf/issues/35)
* Include GRIB as a dataset format, read by `grfive`
  (https://github.com/NCAS-CMS/xnetcdf/issues/34)
* Move the ``zarr_dimension_search`` keyword into ``zarr_options``
  (https://github.com/NCAS-CMS/xnetcdf/issues/42)
* Rename the ``'netcdf_file'`` backend to ``'scipy'``
  (https://github.com/NCAS-CMS/xnetcdf/issues/40)
* Ignore a dictionary-valued attribute that has no netCDF-4
  representation (https://github.com/NCAS-CMS/xnetcdf/issues/30)

Version 0.3.0
-------------

**2026-11-20**

* Undecode CF decoding in `xarray` datasets
  (https://github.com/NCAS-CMS/xnetcdf/issues/21)
* Fixed tests to work with ``umfive==0.5.0``
  (https://github.com/NCAS-CMS/xnetcdf/issues/20)
* Changed dependency: ``umfive>=0.5.0``

Version 0.2.0
-------------

**2026-10-20**

* Fixed tests to work with ``umfive==0.4.0``
  (https://github.com/NCAS-CMS/xnetcdf/issues/14)
* Changed dependency: ``umfive>=0.4.0``

Version 0.1.0
-------------

**2026-07-17**

* First public release.
