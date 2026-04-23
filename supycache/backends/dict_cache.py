#!/usr/bin/env python
# -*- coding: utf-8 -*-
import time
from collections import defaultdict
from .base import BaseCache


class DictCache(BaseCache):

    def __init__(self, config=None):
        super(DictCache, self).__init__(config)
        self._data = None

    @property
    def data(self):
        pass

    def get(self, key):
        pass

    def set(self, key, value):
        pass

    def delete(self, key):
        pass

    def clear(self):
        pass
