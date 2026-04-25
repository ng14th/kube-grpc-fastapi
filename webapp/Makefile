start-grpc-server:
	poetry run python -m rpc.server

deploy-local:
	docker compose -f deploy/docker-compose-local.yml up --build -d


PROTO_SRC_DIR  := rpc/proto
PROTO_OUT_DIR  := rpc/generated
PYTHON         := .venv/bin/python
PROTO_FILES    := $(shell find $(PROTO_SRC_DIR) -name '*.proto')

.PHONY: start-grpc-server proto-gen fix-proto-imports

proto-gen:
	@mkdir -p $(PROTO_OUT_DIR)
	@touch $(PROTO_OUT_DIR)/__init__.py
	$(PYTHON) -m grpc_tools.protoc \
		-I $(PROTO_SRC_DIR) \
		--python_out=$(PROTO_OUT_DIR) \
		--pyi_out=$(PROTO_OUT_DIR) \
		--grpc_python_out=$(PROTO_OUT_DIR) \
		$(PROTO_FILES)
	@find $(PROTO_OUT_DIR) -type d -exec touch {}/__init__.py \;
	@$(MAKE) fix-proto-imports
	@echo "✓ Proto generation complete"

## Fix bare 'import <name>_pb2' or 'from <path> import <name>_pb2' → relative package import
fix-proto-imports:
	@for f in $$(find $(PROTO_OUT_DIR) -name '*_pb2*' -type f); do \
		sed -i.bak -E 's/^(import|from .* import) ([a-zA-Z0-9_]*_pb2)/from . import \2/g' $$f; \
		rm -f $$f.bak; \
	done
	@echo "✓ Proto imports fixed"