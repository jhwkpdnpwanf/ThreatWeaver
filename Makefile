.PHONY: up deploy normal attack-db attack-egress attack-bruteforce detect respond report down clean

up:
	@echo "[ThreatWeaver] Creating local kind cluster..."
	@echo "TODO: kind create cluster --name threatweaver"

deploy:
	@echo "[ThreatWeaver] Deploying Kubernetes resources..."
	@echo "kubectl apply -f k8s/namespaces/namespaces.yaml"
	@echo "kubectl apply -f k8s/services/"
	@echo "kubectl apply -f k8s/security/network-policies/"

normal:
	@echo "[ThreatWeaver] Generating normal traffic events..."
	python scenarios/normal-traffic/generate.py

attack-db:
	@echo "[ThreatWeaver] Running DB direct access scenario..."
	python scenarios/attacks/db-direct-access.py

attack-egress:
	@echo "[ThreatWeaver] Running suspicious egress scenario..."
	python scenarios/attacks/suspicious-egress.py

attack-bruteforce:
	@echo "[ThreatWeaver] Running brute-force simulation scenario..."
	python scenarios/attacks/brute-force-simulation.py

detect:
	@echo "[ThreatWeaver] Running detection engine..."
	python detections/engine.py

respond:
	@echo "[ThreatWeaver] Generating response recommendation..."
	python response/notify.py

report:
	@echo "[ThreatWeaver] Generating markdown report..."
	python reports/templates/generate_report.py

down:
	@echo "[ThreatWeaver] Destroying local kind cluster..."
	@echo "TODO: kind delete cluster --name threatweaver"

clean:
	@echo "[ThreatWeaver] Cleaning generated logs and reports..."
	rm -f logs/*.jsonl
	rm -f reports/output/*.md
