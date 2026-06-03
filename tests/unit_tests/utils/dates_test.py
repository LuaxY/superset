# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
from datetime import datetime

import pytz

from superset.utils.dates import datetime_to_epoch


def test_datetime_to_epoch_unix_epoch_returns_zero() -> None:
    """The Unix epoch itself should map to 0 ms."""
    result = datetime_to_epoch(datetime(1970, 1, 1))
    assert result == 0.0


def test_datetime_to_epoch_known_naive_datetime() -> None:
    """A known naive datetime should produce the expected milliseconds."""
    # 2020-01-01 00:00:00 UTC = 1577836800000 ms since epoch
    result = datetime_to_epoch(datetime(2020, 1, 1))
    assert result == 1577836800000.0


def test_datetime_to_epoch_aware_utc_datetime() -> None:
    """A timezone-aware UTC datetime should produce the same result as naive."""
    aware = pytz.utc.localize(datetime(2020, 1, 1))
    result = datetime_to_epoch(aware)
    assert result == 1577836800000.0


def test_datetime_to_epoch_aware_non_utc_datetime() -> None:
    """A timezone-aware non-UTC datetime should be converted to UTC first."""
    # US/Eastern is UTC-5, so 2020-01-01 05:00:00 EST == 2020-01-01 10:00:00 UTC
    eastern = pytz.timezone("US/Eastern")
    aware = eastern.localize(datetime(2020, 1, 1, 5, 0, 0))
    expected_utc = pytz.utc.localize(datetime(2020, 1, 1, 10, 0, 0))
    assert datetime_to_epoch(aware) == datetime_to_epoch(expected_utc)


def test_datetime_to_epoch_subsecond_precision() -> None:
    """Subsecond components should be reflected in the millisecond result."""
    # 500_000 microseconds = 500 ms
    dttm = datetime(1970, 1, 1, 0, 0, 0, 500_000)
    result = datetime_to_epoch(dttm)
    assert result == 500.0


def test_datetime_to_epoch_before_epoch() -> None:
    """Datetimes before the Unix epoch should produce negative milliseconds."""
    # 1969-12-31 23:59:59 is 1 second before epoch = -1000 ms
    dttm = datetime(1969, 12, 31, 23, 59, 59)
    result = datetime_to_epoch(dttm)
    assert result == -1000.0
