export function historyStatus(data){
  const history=data.sources.find(s=>s.name==='history');
  if(history?.running)return 'Historical sync running';
  if(!data.worker.active)return 'Worker offline';
  if(!data.due)return 'Queue current';
  if(data.retry_waiting>=data.due)return 'Waiting for fund retry';
  if(history?.cooling_down)return 'Provider cooldown';
  return 'Waiting for next request';
}
export function jobStatus(source){
  if(source.running)return 'Running';
  if(source.setup_complete)return 'Setup complete';
  if(source.cooling_down)return 'Provider cooldown';
  if(source.error)return 'Last attempt failed';
  if(source.mode==='manual')return source.last_success?'Manual · last run succeeded':'Manual · not run';
  return source.last_success?'Last sync succeeded':'Waiting for first sync';
}
export function primaryJobs(sources){
  return sources.filter(s=>s.mode==='automatic'||s.running||(s.mode==='setup'&&!s.setup_complete));
}
