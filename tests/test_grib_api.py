"""Tests of reading GRIB with `xnetcdf.Dataset` and the `grfive` backend."""

import pathlib

import grfive
import numpy as np
import pytest

import xnetcdf


@pytest.fixture
def tuv(data_dir):
    return str(data_dir / "tuv_pl.grib")


def _reference(path):
    with grfive.File(path) as f:
        return {n: np.asarray(f[n][...]) for n in ("t", "u", "v")}


def test_dataset_autodetects_grib(tuv):
    """A GRIB path needs no backend to be given."""
    reference = _reference(tuv)
    for path in (tuv, pathlib.Path(tuv)):
        with xnetcdf.Dataset(path) as ds:
            assert ds.backend_library is grfive
            assert ds.dimensions["level"].size == 6
            assert ds.attrs["institution"] == "ECMWF"
            t = ds["t"]
            assert t.shape == (6, 7, 12)
            assert t.dimensions == ("level", "latitude", "longitude")
            assert t.attrs["standard_name"] == "air_temperature"
            np.testing.assert_array_equal(t[...], reference["t"])
            np.testing.assert_array_equal(t[2, 1:3], reference["t"][2, 1:3])
            assert set(ds.variables) >= {"t", "u", "v", "level"}


def test_dataset_grfive_options(tuv):
    """`grfive_options` reach `grfive.File` unchanged."""
    options = {
        "cf_mapping": {"decreasing_atmos_pressure": False, "squeeze": False},
        "profile_options": {"name": "grib"},
    }
    with xnetcdf.Dataset(tuv, grfive_options=options) as ds:
        np.testing.assert_array_equal(
            ds["level"][...], [300, 400, 500, 700, 850, 1000]
        )
        assert ds["t"].shape == (1, 1, 1, 6, 7, 12)


def test_dataset_bad_file(tmp_path):
    from xnetcdf.utils.utils_general import NetCDFError

    path = tmp_path / "junk.grib"
    path.write_bytes(b"junk" * 100)
    with pytest.raises(NetCDFError):
        xnetcdf.Dataset(str(path), backend="grfive")


def test_dataset_grfive_file(tuv):
    """A `grfive.File` instance can be given as the dataset."""
    reference = _reference(tuv)
    with grfive.File(tuv) as f:
        with xnetcdf.Dataset(f) as ds:
            assert ds.backend_library is grfive
            assert ds.backend_api == "pyfive"
            assert ds.dataset is f
            assert ds["t"].shape == (6, 7, 12)
            np.testing.assert_array_equal(ds["t"][...], reference["t"])

        # The caller's File is not closed by closing the Dataset
        np.testing.assert_array_equal(f["t"][...], reference["t"])
