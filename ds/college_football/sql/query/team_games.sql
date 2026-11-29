SELECT
    g.event_id,
    g.game_date,
    g.season_year,
    g.week,
    home.team AS home_team,
    g.home_score,
    away.team AS away_team,
    g.away_score,
    g.status
FROM fbs.games g
JOIN fbs.teams home
    ON g.home_team_id = home.team_id
JOIN fbs.teams away
    ON g.away_team_id = away.team_id
LIMIT 20;