.PHONY: up down logs migrate makemigrations loaddata createsuperuser shell

up:
	sudo docker-compose up -d

build:
	sudo docker-compose up --build -d

down:
	sudo docker-compose down

logs:
	sudo docker-compose logs -f django

migrate:
	sudo docker-compose exec django python src/manage.py migrate

makemigrations:
	sudo docker-compose exec django python src/manage.py makemigrations

loaddata:
	sudo docker-compose exec django python src/manage.py loaddata fixtures/orders.json fixtures/specializations.json

createsuperuser:
	sudo docker-compose exec django python src/manage.py createsuperuser

shell:
	sudo docker-compose exec django python src/manage.py shell

create_mock_users:
	sudo docker-compose exec django python src/manage.py create_mock_users