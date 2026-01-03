# Intella Hiring Challenges

This is a repository with my solution to Intella Hiring Challenge for a backend position.

# Project structure

## Branch structure

`directives`: It contains the project directives provided from intella
`main`: Production-ready code, always runnable
`develop`: integration branch for features, reflects latest development changes

## scaffolding

.\
├── backend\
│   ├── Dockerfile\
│   ├── README.md\
│   ├── requirements.txt `dependency file`\
│   ├── src `source code`\
│   │   ├── database.py\
│   │   ├── logger_config.py\
│   │   ├── main.py\
│   │   ├── models `models used to instiatiate table and SQL objects`\
│   │   ├── routes `routes`\
│   │   │   ├── v1 `routes version 1`\
│   │   │   └── v2 `routes version 2`\
│   │   ├── schemas `schema for the management of payload or response`\
│   │   └── utils `generic utils tool like seeder`\
│   └── tests `test folder`\
│       └── routes `test routes`\
├── docker-compose.yaml\
└── README.md

# HOW TO RUN

1. move inside the folder `intella-hiring-challenges'
2. run `docker compose up` 
-> this istantiates the backend and an empty database

## seeding and testing
After the start:\
3. Seed the database:\
    1. enter inside docker container
    `docker exec -it intella-hiring-challenges-backend-1 /bin/bash`\
    2. execute following command:
    `python -m src.utils.seeder`\

4. Test
    1. enter inside docker container\
    `docker exec -it intella-hiring-challenges-backend-1 /bin/bash`
    2. run pytest

# Consideration on the challenge

## Framework
This test contains a simple backend written in python using FastAPI framework.

## ER scheme

Simple ER scheme following given hiearchy and data modelling.

- I've preferred have a separate status as single point of true, it also possibile use an enum class inside of satellite
- the same reasoning it could be possible with parameter with field unit_of_measurment and parameter_type but for this PoC I preffered keep it more simple and fast

![alt text](<Er.png>)

## ORM and schema
For the ORM and schema, I used `SQLAlchemy` and `Pydantic`. Although there is a valid option to use SQLModel (which is built on top of `SQLAlchemy` and `Pydantic` by Tiangolo), I found it to be still somewhat immature. For scenarios that might become more complex, I preferred to stick with `SQLAlchemy` and `Pydantic` for greater stability and flexibility.

## API versioning
You'll find a simple example of API versioning and how I'd manange two different versioning.
This is limitated only to health routes

## Containerarizazion
I create this project starting from docker container, this because give me a better trust of portability of the porject and in this way I can avoid to use the virtual environment that it is a powerfull tool but in this way is self contained by definition

## Time Dedicated
I saw that time expected is 8 hours, I believe that I worked on this, non consecutive 13 hrs.

I believe also that 8 hours understimates the great quantity of work.

## Use of the AI
I've used the AI, generally to write routes and its documentation.
After a review and simple tests, I've validated its works

## tests
I've written two simple tests unsig the already deployed database, the best practice would like that create or mock an alternative database

