CREATE TABLE IF NOT EXISTS fbs.passing (
    play_id             BIGINT PRIMARY KEY REFERENCES fbs.plays(play_id),
    passer_id 

);

/* 
[
  {
    "gameId": 0,
    "playId": "playId",
    "driveId": "driveId",
    "season": 0,
    "week": 0,
    "seasonType": "regular",
    "offenseId": 0,
    "offense": "offense",
    "offenseConference": "offenseConference",
    "defenseId": 0,
    "defense": "defense",
    "defenseConference": "defenseConference",
    "period": 0,
    "clock": {
      "minutes": 0,
      "seconds": 0
    },
    "down": 0,
    "distance": 0,
    "playText": "playText",
    "passerId": "passerId",
    "passer": "passer",
    "targetId": "targetId",
    "target": "target",
    "outcome": "completion",
    "airYards": 0,
    "passDepth": "short",
    "passDirection": "left",
    "passLocation": "short left",
    "totalYards": 0,
    "yardsAfterCatch": 0,
    "startYardline": 0,
    "startYardsToGoal": 0,
    "targetYardsToGoal": 0,
    "isSpike": true,
    "isThrowaway": true,
    "isIntentionalGrounding": true,
    "completionProbability": 0,
    "cpoe": 0,
    "parseStatus": "complete",
    "ppa": 0,
    "success": true,
    "locationAnalysisEligible": true
  }
]

*/