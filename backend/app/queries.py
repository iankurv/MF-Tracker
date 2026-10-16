"""Bounded reads for the latest evidence; historical rows remain stored."""
from sqlalchemy import select, func, and_
from app.models import Score


def latest_scores(db, version, codes=None):
    latest = select(Score.code, func.max(Score.as_of).label('as_of')).where(Score.version == version)
    if codes is not None:
        latest = latest.where(Score.code.in_(codes))
    latest = latest.group_by(Score.code).subquery()
    query = select(Score).join(latest, and_(Score.code == latest.c.code, Score.as_of == latest.c.as_of)).where(Score.version == version)
    return {score.code: score for score in db.scalars(query)}
