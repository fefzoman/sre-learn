PYTHON ?= python3
.PHONY: test build verify siblings observer-test
test:
	$(PYTHON) tools/check_links.py
	$(MAKE) -C homelabs/foundations test
	$(PYTHON) -m unittest discover -s tests -v
build:
	$(PYTHON) tools/build.py
verify: test
	$(PYTHON) tools/build.py --check
siblings:
	$(PYTHON) tools/check_links.py --siblings ..
observer-test:
	$(MAKE) -C homelabs/foundations bin/check
	$(PYTHON) -m unittest discover -s tests -p test_observer.py -v
