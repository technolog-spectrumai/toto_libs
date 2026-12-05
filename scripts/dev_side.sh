#!/bin/bash
# Local side services for development: Redis, a Celery worker and Celery beat.
# Reads .env when present, logs each service to its own file in the current
# directory, and stops all three on Ctrl+C.

if [ -f .env ]; then
    echo "📦 Loading environment variables from .env"
    export $(grep -v '^#' .env | xargs)
fi

export REDIS_HOST=localhost
echo "🌐 REDIS_HOST set to $REDIS_HOST"

# Redis wants memory overcommit; set it now and keep it after a reboot.
echo "🔧 Setting vm.overcommit_memory = 1"
sudo sysctl vm.overcommit_memory=1
echo "vm.overcommit_memory = 1" | sudo tee -a /etc/sysctl.conf > /dev/null

PIDS=()
start() {  # start <label> <logfile> <command...>
    local label=$1 log=$2
    shift 2
    echo "▶ Starting $label..."
    "$@" > "$log" 2>&1 &
    PIDS+=($!)
    echo "✅ $label PID: $!"
}

stop_all() {
    echo "🧹 Shutting down..."
    kill "${PIDS[@]}" 2>/dev/null
    wait
    echo "✅ All services stopped."
    exit 0
}
trap stop_all SIGINT

start "Redis" redis.log redis-server
start "Celery worker" celery_worker.log celery -A toto worker --loglevel=info
start "Celery beat" celery_beat.log celery -A toto beat --loglevel=info

wait
