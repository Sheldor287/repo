RENAMES = {
    "TEAM_RENAMES": {
        "id": "team_id",
        "school": "team_name",
        "constuctionYear": "construction_year",
        "alternateNames": "alternate_names",
        "alternateColors": "alternate_colors"
        },
    "LOC_RENAMES": {
        "id": "location_id",
        "school": "team_name",
        "name": "stadium_name",
        "countryCode": "country_code",
        "elevation": "elevation_meters",
        "capacity": "stadium_capacity",
        "constructionYear": "stadium_construction_year",
        "grass": "has_grass",
        "dome": "has_dome"
    },
    "CONF_RENAMES": {
        "conferenceId": "conference_id",
        "conference": "conference_name",
        "teamId": "team_id",
        "team": "team_name", 
        "startYear": "start_year",
        "endYear": "end_year"
    },
    "GAME_RENAMES": {
        "id": "game_id",
        "seasonType": "season_type",
        "startDate": "start_date",
        "startTimeTBD": "start_time_tbd",
        "completed": "completed",
        "neutralSite": "neutral_site",
        "conferenceGame": "conference_game",
        "venueId": "location_id",
        "venue": "stadium_name",
        "homeId": "home_team_id",
        "homeTeam": "home_team_name",
        "homeConference": "home_conference",
        "homeClassification": "home_classification",
        "homePoints": "home_score",
        "homeLineScores": "home_scoreline",
        "awayId": "away_team_id",
        "awayTeam": "away_team_name",
        "awayConference": "away_conference",
        "awayClassification": "away_classification",
        "awayPoints": "away_score",
        "awayLineScores": "away_scoreline",
        "highlights": "highlights",
        "attendance": "attendance",
        "homePostgameWinProbability": "home_postgame_win_probability",
        "homePregameElo": "home_pregame_elo",
        "homePostgameElo": "home_postgame_elo",
        "awayPostgameWinProbability": "away_postgame_win_probability",
        "awayPregameElo": "away_pregame_elo",
        "awayPostgameElo": "away_postgame_elo",
        "excitementIndex": "excitement_index",
    }
}
DATA_FILES = {
    "teams": "full_teams.json",
    "conferences": "team_conferences.json",
    "games": "games_2026.json"
}
