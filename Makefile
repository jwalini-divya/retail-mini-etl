.PHONY: install run test all

install:
python -m pip install -r requirements.txt

run:
python src/etl.py

test:
python -m pytest -q

all: install run test
