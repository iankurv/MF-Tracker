from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo
def bootstrap_cutoff(today):
    """Recent daily NAV bootstrap window; long-history completion stays separate."""
    return today-timedelta(days=31)

def history_cutoff(today):
    """Five calendar years, plus ten days for anniversary/trading-day alignment."""
    try:
        anniversary=today.replace(year=today.year-5)
    except ValueError:
        anniversary=today.replace(year=today.year-5,day=28)
    return anniversary-timedelta(days=10)

def bulk_history_windows(today, start=None):
    """AMFI permits at most 90 calendar days per historical report."""
    current=max(start or history_cutoff(today),history_cutoff(today))
    last=bootstrap_cutoff(today)-timedelta(days=1)
    while current<=last:
        end=min(current+timedelta(days=89),last)
        yield current,end
        current=end+timedelta(days=1)

def daily_slot(now):
    local=now.replace(tzinfo=timezone.utc).astimezone(ZoneInfo("Asia/Kolkata"))
    slot=local.replace(hour=23,minute=30,second=0,microsecond=0)
    if local<slot: slot-=timedelta(days=1)
    return slot.astimezone(timezone.utc).replace(tzinfo=None)
def retry_seconds(header, failures, now):
    delay=min(86400,900*2**min(max(failures-1,0),7))
    if header:
        try: requested=float(header)
        except ValueError:
            try: requested=(parsedate_to_datetime(header).astimezone(timezone.utc).replace(tzinfo=None)-now).total_seconds()
            except (ValueError,TypeError,OverflowError): requested=0
        delay=max(delay,requested)
    return delay
