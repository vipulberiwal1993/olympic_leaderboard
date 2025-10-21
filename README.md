## System Design With Redis

### HLD
* [High Level Design](https://drive.google.com/file/d/1usxu6kOmETBRGeYJNMeVvPUoUGDCJm-K/view?usp=sharing)


### Setup Flask Server
* Create virtual env: ```python3 -m venv venv```, Activate: ```source venv/bin/activate```
* Install ```pip3 install -r requirements.txt```
* Start your flask server.

### Redis Insight from Machine
* Run this to get the Ip address of internal docker network. ```docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' redis```
* Use that Ip address to point the redis insight.
* ![See the config in image](image.png)


### Orchestrator
* A Hook to Orchestrate a game, which will spin infra like producer and redis stream.
* Send event server to start the sport events
* Orchestrator would know the which games are currently played - need hashes 
* For now set one consumer which is leaderboard



