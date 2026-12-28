PYTHON ?= python3
GO ?= go
.PHONY: test build verify siblings go-test race
test:
	$(PYTHON) tools/check_links.py
	$(PYTHON) -m unittest discover -s tests -v
	$(MAKE) -C homelabs/foundations test
build:
	$(PYTHON) tools/build.py
verify: test
	$(PYTHON) tools/build.py --check
siblings:
	$(PYTHON) tools/check_links.py --siblings ..
go-test:
	cd homelabs/observer && $(GO) test ./...
race:
	cd homelabs/observer && $(GO) test -race ./...
