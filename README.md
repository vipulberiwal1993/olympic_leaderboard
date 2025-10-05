## System Design With Redis

### HLD
* [High Level Design](https://drive.google.com/file/d/1usxu6kOmETBRGeYJNMeVvPUoUGDCJm-K/view?usp=sharing)


### Setup Flask Server
* Create virtual env: ```python3 -m venv venv```, Activate: ```source venv/bin/activate```
* Install ```pip3 install -r requirements.txt```
* Start your flask server.

### Redis Insight from Machine
* Run this to get the Ip address of internal docker network. ```docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' redis```
* Use that Ip address
* ![See the config in image](image.png)


