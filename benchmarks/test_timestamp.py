"""Benchmarks for zerver.lib.timestamp — datetime/timestamp utilities."""

import datetime

import pytest

from zerver.lib.timestamp import (
    ceiling_to_day,
    ceiling_to_hour,
    convert_to_UTC,
    datetime_to_timestamp,
    floor_to_day,
    floor_to_hour,
    timestamp_to_datetime,
)

UTC = datetime.timezone.utc
SAMPLE_DT = datetime.datetime(2024, 6, 15, 14, 30, 45, tzinfo=UTC)
SAMPLE_TIMESTAMP = 1718458245.0
NAIVE_DT = datetime.datetime(2024, 6, 15, 14, 30, 45)


@pytest.mark.benchmark
def test_floor_to_hour():
    floor_to_hour(SAMPLE_DT)


@pytest.mark.benchmark
def test_floor_to_day():
    floor_to_day(SAMPLE_DT)


@pytest.mark.benchmark
def test_ceiling_to_hour():
    ceiling_to_hour(SAMPLE_DT)


@pytest.mark.benchmark
def test_ceiling_to_day():
    ceiling_to_day(SAMPLE_DT)


@pytest.mark.benchmark
def test_timestamp_to_datetime():
    timestamp_to_datetime(SAMPLE_TIMESTAMP)


@pytest.mark.benchmark
def test_datetime_to_timestamp():
    datetime_to_timestamp(SAMPLE_DT)


@pytest.mark.benchmark
def test_convert_to_UTC_naive():
    convert_to_UTC(NAIVE_DT)


@pytest.mark.benchmark
def test_convert_to_UTC_aware():
    convert_to_UTC(SAMPLE_DT)
