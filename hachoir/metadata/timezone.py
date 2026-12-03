from datetime import tzinfo, timedelta


class TimezoneUTC(tzinfo):
    """UTC timezone"""
    ZERO = timedelta(0)

    def utcoffset(self, dt):
        return TimezoneUTC.ZERO

    def tzname(self, dt):
        return "UTC"

    def dst(self, dt):
        return TimezoneUTC.ZERO

    def __repr__(self):
        return "<TimezoneUTC delta=0, name='UTC'>"


class Timezone(TimezoneUTC):
    """Fixed offset from UTC, in hours and minutes."""

    def __init__(self, hours, minutes=0):
        total_minutes = hours * 60 + minutes
        self._offset = timedelta(minutes=total_minutes)
        sign = "+" if total_minutes >= 0 else "-"
        total_minutes = abs(total_minutes)
        self._name = "%s%02u%02u" % (
            sign, total_minutes // 60, total_minutes % 60)

    def utcoffset(self, dt):
        return self._offset

    def tzname(self, dt):
        return self._name

    def __repr__(self):
        return "<Timezone delta=%s, name='%s'>" % (
            self._offset, self._name)


UTC = TimezoneUTC()


def createTimezone(hours, minutes=0):
    if hours or minutes:
        return Timezone(hours, minutes)
    else:
        return UTC
