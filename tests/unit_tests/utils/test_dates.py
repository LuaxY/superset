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

from superset.utils.dates import datetime_to_epoch, EPOCH


def test_datetime_to_epoch_at_epoch() -> None:
    """The Unix epoch itself should map to 0.0 milliseconds."""
    assert datetime_to_epoch(EPOCH) == 0.0


def test_datetime_to_epoch_known_date() -> None:
    """A well-known timestamp should produce the expected ms value."""
    # 2021-01-01 00:00:00 UTC == 1609459200000 ms since epoch
    dttm = datetime(2021, 1, 1, 0, 0, 0)
    assert datetime_to_epoch(dttm) == 1609459200000.0


def test_datetime_to_epoch_with_utc_timezone() -> None:
    """A timezone-aware UTC datetime should give the same result as naive."""
    dttm_naive = datetime(2021, 6, 15, 12, 30, 0)
    dttm_utc = pytz.utc.localize(dttm_naive)
    assert datetime_to_epoch(dttm_utc) == datetime_to_epoch(dttm_naive)


def test_datetime_to_epoch_with_non_utc_timezone() -> None:
    """A timezone-aware non-UTC datetime should be converted to UTC first."""
    eastern = pytz.timezone("US/Eastern")
    # 2021-06-15 12:00 EDT (UTC-4) == 2021-06-15 16:00 UTC
    dttm_eastern = eastern.localize(datetime(2021, 6, 15, 12, 0, 0))
    dttm_utc_equivalent = datetime(2021, 6, 15, 16, 0, 0)
    assert datetime_to_epoch(dttm_eastern) == datetime_to_epoch(dttm_utc_equivalent)


def test_datetime_to_epoch_before_epoch() -> None:
    """Dates before the Unix epoch should yield negative millisecond values."""
    dttm = datetime(1969, 12, 31, 23, 59, 59)
    assert datetime_to_epoch(dttm) == -1000.0
