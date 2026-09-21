from datetime import datetime
from math import isfinite

class HistoryDataError(ValueError):
    pass

def validate_history(payload, cutoff, today):
    if not isinstance(payload,dict) or not isinstance(payload.get('data'),list):
        raise HistoryDataError('Malformed historical response')
    rows=payload['data']
    if not rows: raise HistoryDataError('Empty historical response')
    values={}
    for index,row in enumerate(rows):
        try:
            day=datetime.strptime(row['date'],'%d-%m-%Y').date()
            if day<cutoff: continue
            value=float(row['nav'])
            if not isfinite(value) or value<=0 or day>today:
                raise ValueError('NAV must be finite and positive; date cannot be in the future')
            if day in values and values[day]!=value:
                raise ValueError('Conflicting NAVs on the same date')
            values[day]=value  # Identical repeated rows are safe to deduplicate.
        except (ValueError,KeyError,TypeError) as exc:
            raise HistoryDataError(f'Historical row {index+1}: {exc}') from exc
    if not values: raise HistoryDataError('No historical NAVs in requested date range')
    return sorted(values.items())
