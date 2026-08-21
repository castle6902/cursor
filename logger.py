"""Application-wide logger.

The business modules import ``log`` from this module (``from logger import log``)
and use the standard ``info`` / ``debug`` / ``warning`` / ``error`` methods.
"""

import logging
import sys

log = logging.getLogger("lap")

if not log.handlers:
    _handler = logging.StreamHandler(sys.stdout)
    _handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    log.addHandler(_handler)
    log.setLevel(logging.INFO)
    log.propagate = False
