CREATE TABLE IF NOT EXISTS fbs.punting (
    play_id             BIGINT PRIMARY KEY REFERENCES fbs.plays(play_id),
    

    
    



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
    "puntingTeamId": 0,
    "puntingTeam": "puntingTeam",
    "puntingConference": "puntingConference",
    "receivingTeamId": 0,
    "receivingTeam": "receivingTeam",
    "receivingConference": "receivingConference",
    "period": 0,
    "clock": {
      "minutes": 0,
      "seconds": 0
    },
    "down": 0,
    "distance": 0,
    "playType": "playType",
    "playText": "playText",
    "punterId": "punterId",
    "punter": "punter",
    "receiverId": "receiverId",
    "receiver": "receiver",
    "returnerId": "returnerId",
    "returner": "returner",
    "blockerId": "blockerId",
    "blocker": "blocker",
    "countsAsPunt": true,
    "countsAsReturn": true,
    "startYardsToGoal": 0,
    "puntYards": 0,
    "returnYards": 0,
    "returnerYards": 0,
    "netPuntYards": 0,
    "kickEndYardline": 0,
    "endYardline": 0,
    "isTouchback": true,
    "isFairCatch": true,
    "isOutOfBounds": true,
    "isDowned": true,
    "isBlocked": true,
    "isMuffed": true,
    "isReturnTouchdown": true,
    "isReceivingTeamTurnover": true,
    "hasPenalty": true,
    "parseStatus": "complete"
  }
]
*/