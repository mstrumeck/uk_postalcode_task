FROM python:3.14 AS base

ENV PYTHONFAULTHANDLER=1 \
    PYTHONHASHSEED=random \
    PYTHONUNBUFFERED=1

WORKDIR /app

FROM base AS build

ENV PIP_DEFAULT_TIMEOUT=100 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    POETRY_VERSION=1.8.2

RUN pip install "poetry==$POETRY_VERSION"

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false && poetry install --no-root --no-interaction --no-ansi

FROM base AS runtime

COPY --from=build /usr/local/lib/python3.14/site-packages/ /usr/local/lib/python3.14/site-packages/
COPY --from=build /usr/local/bin/ /usr/local/bin/

WORKDIR /usr/src
ENV PYTHONPATH=/usr/src

COPY . .

RUN poetry config virtualenvs.create false && poetry install --no-interaction --no-ansi --only main

COPY src ./src

ENTRYPOINT ["validate-postcode"]

CMD ["--help"]

FROM runtime AS test

COPY tests ./tests
COPY pytest.ini .

RUN poetry install --no-interaction --no-ansi

ENTRYPOINT []

CMD ["pytest", "-vv"]