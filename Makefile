up:
	docker-compose up -d --build

load-data:
	docker-compose exec app python src/load_data.py

agent:
	docker-compose exec app python src/sql_agent.py
