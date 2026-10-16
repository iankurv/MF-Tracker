export function fundFacts(fund, now = new Date()) {
  const today = new Intl.DateTimeFormat('en-CA', {timeZone:'Asia/Kolkata', year:'numeric', month:'2-digit', day:'2-digit'}).format(now);
  const nav = fund.nav?.at(-1);
  const ter = fund.expense_ratio;
  const date = value => new Intl.DateTimeFormat('en-GB', {day:'2-digit', month:'short', year:'numeric', timeZone:'UTC'}).format(new Date(value+'T00:00:00Z'));
  return [
    [nav?.date === today ? 'Today’s NAV' : 'Latest published NAV',
      nav ? new Intl.NumberFormat('en-IN', {style:'currency', currency:'INR', minimumFractionDigits:4, maximumFractionDigits:4}).format(nav.value) : 'Unavailable',
      nav ? 'As of '+date(nav.date)+(nav.date === today ? '' : ' · Today’s NAV is not available yet') : 'Awaiting published NAV'],
    ['Expense ratio (TER)', ter?.value != null ? (ter.value*100).toFixed(2)+'% p.a.' : 'Unavailable',
      ter?.value != null ? 'As of '+date(ter.as_of)+' · For this plan' : 'No expense ratio loaded for this plan'],
  ];
}
