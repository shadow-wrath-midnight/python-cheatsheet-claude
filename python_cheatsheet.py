#!/usr/bin/env python3
"""
==============================================================================
PYTHON CHEAT SHEET  (runnable)
==============================================================================
Focus areas: core Python, data mining with requests.Session, MySQL/SQL,
pandas/numpy, and financial analysis.

How to use this file
--------------------
* Every section is a function named sNN_something().
* Run everything that works offline:        python cheatsheet.py
* Run one section:                          python cheatsheet.py s05
* List sections:                            python cheatsheet.py --list
* Sections that need third-party packages or a live server (requests, MySQL,
  pandas, numpy, yfinance...) are guarded: they print a note and skip if the
  package is missing, and the network / MySQL examples are only *defined*, not
  executed, so nothing here touches the internet by default.

Optional installs:
    pip install requests beautifulsoup4 lxml
    pip install mysql-connector-python pymysql sqlalchemy
    pip install numpy pandas matplotlib yfinance numpy-financial

Contents
--------
 s01  Basics: variables, types, operators
 s02  Numbers: int, float, Decimal, Fraction, math, rounding
 s03  Strings
 s04  Lists
 s05  Tuples and namedtuples
 s06  Sets
 s07  Dictionaries and collections
 s08  Control flow: if / loops / match
 s09  Comprehensions and generators
 s10  Functions, lambdas, closures, decorators
 s11  Classes, dataclasses, enums, ABCs
 s12  Exceptions
 s13  Files: open, pathlib, csv, json
 s14  Dates and times
 s15  Regular expressions
 s16  itertools, functools, operator
 s17  Context managers, iterators, typing
 s18  Concurrency: threads, processes, asyncio
 s19  Logging, argparse, testing, debugging
 s20  requests.Session for data mining
 s21  HTML parsing and scraping patterns
 s22  SQL with sqlite3 (runnable) - parameterized queries
 s23  MySQL: connector, pymysql, SQLAlchemy
 s24  numpy
 s25  pandas
 s26  Financial analysis: returns, risk, indicators
 s27  Financial math: time value of money, Decimal money
 s28  Data pipelines: putting it together
==============================================================================
"""

# ----------------------------------------------------------------------------
# Standard library imports (always available)
# ----------------------------------------------------------------------------

# Import whole modules when you will use many things from them.
import sys
import os
import re
import json
import csv
import math
import time
import random
import logging
import argparse
import sqlite3
import statistics
import textwrap
import itertools
import functools
import operator
import threading
import asyncio
import io
import tempfile
import unittest
import contextlib
import abc
import enum
import copy
import heapq
import bisect
import string
import typing

# Import specific names when you only need one or two things.
from collections import (
    namedtuple, defaultdict, Counter, OrderedDict, deque, ChainMap,
)
from dataclasses import dataclass, field, asdict, astuple
from datetime import datetime, date, time as dtime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN, getcontext
from fractions import Fraction
from pathlib import Path
from typing import Optional, Union, Iterable, Iterator, Callable, Any
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed


# ----------------------------------------------------------------------------
# Optional third-party imports. Wrap in try/except so the file still loads
# when a package is not installed.
# ----------------------------------------------------------------------------

# Each flag tells later sections whether the package is available.
try:
    import requests
    HAVE_REQUESTS = True
except ImportError:
    requests = None
    HAVE_REQUESTS = False

try:
    from bs4 import BeautifulSoup
    HAVE_BS4 = True
except ImportError:
    BeautifulSoup = None
    HAVE_BS4 = False

try:
    import numpy as np
    HAVE_NUMPY = True
except ImportError:
    np = None
    HAVE_NUMPY = False

try:
    import pandas as pd
    HAVE_PANDAS = True
except ImportError:
    pd = None
    HAVE_PANDAS = False

try:
    import mysql.connector
    HAVE_MYSQL_CONNECTOR = True
except ImportError:
    mysql = None
    HAVE_MYSQL_CONNECTOR = False

try:
    import pymysql
    HAVE_PYMYSQL = True
except ImportError:
    pymysql = None
    HAVE_PYMYSQL = False

try:
    import sqlalchemy
    HAVE_SQLALCHEMY = True
except ImportError:
    sqlalchemy = None
    HAVE_SQLALCHEMY = False


# ----------------------------------------------------------------------------
# Helper used by every section to print a banner.
# ----------------------------------------------------------------------------

# A tiny function that prints a heading so the output is easy to scan.
def banner(title):
    print()
    print("=" * 70)
    print(title)
    print("=" * 70)


# A tiny function that prints a label and a value on one line.
def show(label, value=""):
    print(f"{label:<34} {value}")


# ============================================================================
# s01  BASICS
# ============================================================================

def s01_basics():
    banner("s01  Basics: variables, types, operators")

    # Variables are names bound to objects; no declaration, no type keyword.
    x = 10
    name = "Ada"
    pi_ish = 3.14159
    is_ready = True
    nothing = None
    show("x, name, pi_ish", (x, name, pi_ish))

    # type() tells you the type of an object; isinstance() checks it.
    show("type(x)", type(x))
    show("isinstance(x, int)", isinstance(x, int))
    show("isinstance(x, (int, float))", isinstance(x, (int, float)))

    # bool is a subclass of int, so True == 1 and False == 0.
    show("True + True", True + True)
    show("isinstance(True, int)", isinstance(True, int))

    # Multiple assignment: assign several names in one line.
    a, b, c = 1, 2, 3
    show("a, b, c", (a, b, c))

    # Chained assignment: give several names the same value.
    p = q = r = 0
    show("p, q, r", (p, q, r))

    # Swap two variables without a temp variable.
    a, b = b, a
    show("swapped a, b", (a, b))

    # Star-unpacking: grab "the rest" into a list.
    first, *middle, last = [1, 2, 3, 4, 5]
    show("first, middle, last", (first, middle, last))

    # Arithmetic operators.
    show("7 + 2", 7 + 2)
    show("7 - 2", 7 - 2)
    show("7 * 2", 7 * 2)
    show("7 / 2   (true division)", 7 / 2)
    show("7 // 2  (floor division)", 7 // 2)
    show("7 % 2   (modulo)", 7 % 2)
    show("7 ** 2  (power)", 7 ** 2)
    show("-7 // 2 (floors toward -inf)", -7 // 2)
    show("divmod(17, 5)", divmod(17, 5))

    # Augmented assignment operators modify a variable in place.
    n = 5
    n += 3
    n *= 2
    n -= 1
    n //= 3
    show("n after += *= -= //=", n)

    # Comparison operators return bool; they can be chained.
    show("1 < 2 < 3", 1 < 2 < 3)
    show("1 == 1.0", 1 == 1.0)
    show("'a' < 'b'", "a" < "b")

    # == compares values; "is" compares identity (same object in memory).
    list_a = [1, 2]
    list_b = [1, 2]
    show("list_a == list_b", list_a == list_b)
    show("list_a is list_b", list_a is list_b)

    # Use "is" only for None, True, False.
    show("nothing is None", nothing is None)

    # Logical operators: and, or, not. They short-circuit.
    show("True and False", True and False)
    show("True or False", True or False)
    show("not True", not True)

    # and/or return one of their operands, not just True/False.
    show("'' or 'default'", "" or "default")
    show("'value' and 'other'", "value" and "other")

    # Falsy values: None, False, 0, 0.0, "", [], (), {}, set(). Everything else is truthy.
    falsy = [None, False, 0, 0.0, "", [], (), {}, set()]
    show("all falsy?", all(not v for v in falsy))

    # Membership operators: in / not in.
    show("3 in [1, 2, 3]", 3 in [1, 2, 3])
    show("'a' in 'banana'", "a" in "banana")
    show("'z' not in 'banana'", "z" not in "banana")

    # Bitwise operators work on integers.
    show("5 & 3 (and)", 5 & 3)
    show("5 | 3 (or)", 5 | 3)
    show("5 ^ 3 (xor)", 5 ^ 3)
    show("~5 (not)", ~5)
    show("1 << 4 (shift left)", 1 << 4)
    show("256 >> 2 (shift right)", 256 >> 2)

    # Conditional expression (ternary).
    age = 20
    label = "adult" if age >= 18 else "minor"
    show("ternary", label)

    # The walrus operator := assigns inside an expression (Python 3.8+).
    data = [1, 2, 3, 4]
    if (count := len(data)) > 3:
        show("walrus count", count)

    # Type conversion functions.
    show("int('42')", int("42"))
    show("float('3.5')", float("3.5"))
    show("str(99)", str(99))
    show("bool('')", bool(""))
    show("list('abc')", list("abc"))
    show("tuple([1, 2])", tuple([1, 2]))
    show("set([1, 1, 2])", set([1, 1, 2]))
    show("int('ff', 16)", int("ff", 16))
    show("int(3.9) truncates", int(3.9))

    # Numbers can use underscores for readability and different bases.
    big = 1_000_000
    show("1_000_000", big)
    show("0b1010, 0o17, 0xFF", (0b1010, 0o17, 0xFF))

    # Python ints have unlimited size.
    show("2 ** 100", 2 ** 100)

    # Useful built-ins.
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    show("len", len(nums))
    show("min / max", (min(nums), max(nums)))
    show("sum", sum(nums))
    show("sorted", sorted(nums))
    show("abs(-5)", abs(-5))
    show("round(2.567, 2)", round(2.567, 2))
    show("pow(2, 10)", pow(2, 10))
    show("pow(2, 10, 1000)  (mod)", pow(2, 10, 1000))
    show("any / all", (any(n > 8 for n in nums), all(n > 0 for n in nums)))

    # print() options: sep, end, file.
    print("a", "b", "c", sep="-", end="!\n")

    # input() reads a line from the keyboard (not called here so the script
    # does not pause). Example:  answer = input("Name? ")

    # id() shows object identity; dir() lists attributes; help() shows docs.
    show("dir(int)[:3]", dir(int)[:3])

    # Names that are conventions: _private, __mangled, __dunder__, CONSTANT.
    MAX_RETRIES = 3   # UPPER_CASE signals a constant (not enforced)
    _internal = "hint: not part of public API"
    show("MAX_RETRIES", MAX_RETRIES)
    show("_internal", _internal)


# ============================================================================
# s02  NUMBERS
# ============================================================================

def s02_numbers():
    banner("s02  Numbers: int, float, Decimal, Fraction, math")

    # Floats are binary approximations; this is why 0.1 + 0.2 != 0.3.
    show("0.1 + 0.2", 0.1 + 0.2)
    show("0.1 + 0.2 == 0.3", 0.1 + 0.2 == 0.3)

    # Compare floats with math.isclose instead of ==.
    show("math.isclose(0.1+0.2, 0.3)", math.isclose(0.1 + 0.2, 0.3))

    # Decimal gives exact base-10 arithmetic. Build from STRINGS, not floats.
    d1 = Decimal("0.1")
    d2 = Decimal("0.2")
    show("Decimal 0.1 + 0.2", d1 + d2)
    show("Decimal(0.1) from float", Decimal(0.1))

    # Set Decimal precision (number of significant digits) globally.
    getcontext().prec = 28
    show("Decimal('1') / Decimal('3')", Decimal("1") / Decimal("3"))

    # quantize() rounds a Decimal to a fixed number of places: good for money.
    price = Decimal("19.995")
    show("quantize HALF_UP", price.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    show("quantize HALF_EVEN", price.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN))

    # Python's built-in round() uses banker's rounding (round-half-to-even).
    show("round(0.5), round(1.5), round(2.5)", (round(0.5), round(1.5), round(2.5)))

    # Fraction keeps exact rational numbers.
    f = Fraction(1, 3) + Fraction(1, 6)
    show("Fraction(1,3)+Fraction(1,6)", f)
    show("Fraction('0.75')", Fraction("0.75"))

    # complex numbers are built in; use j for the imaginary part.
    z = 3 + 4j
    show("abs(3+4j)", abs(z))
    show("z.real, z.imag", (z.real, z.imag))

    # math module: common functions and constants.
    show("math.pi", math.pi)
    show("math.e", math.e)
    show("math.sqrt(16)", math.sqrt(16))
    show("math.floor(-2.5)", math.floor(-2.5))
    show("math.ceil(-2.5)", math.ceil(-2.5))
    show("math.trunc(-2.5)", math.trunc(-2.5))
    show("math.log(math.e)", math.log(math.e))
    show("math.log10(1000)", math.log10(1000))
    show("math.log2(8)", math.log2(8))
    show("math.exp(1)", math.exp(1))
    show("math.factorial(6)", math.factorial(6))
    show("math.gcd(12, 18)", math.gcd(12, 18))
    show("math.comb(5, 2)", math.comb(5, 2))
    show("math.perm(5, 2)", math.perm(5, 2))
    show("math.hypot(3, 4)", math.hypot(3, 4))
    show("math.degrees(math.pi)", math.degrees(math.pi))
    show("math.sin(math.pi / 2)", math.sin(math.pi / 2))

    # math.fsum adds floats with less accumulated error than sum().
    vals = [0.1] * 10
    show("sum(vals)", sum(vals))
    show("math.fsum(vals)", math.fsum(vals))

    # Special float values.
    inf = float("inf")
    nan = float("nan")
    show("inf > 10**100", inf > 10 ** 100)
    show("nan == nan", nan == nan)
    show("math.isnan(nan)", math.isnan(nan))
    show("math.isinf(inf)", math.isinf(inf))

    # statistics module: basic stats without numpy.
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    show("statistics.mean", statistics.mean(data))
    show("statistics.median", statistics.median(data))
    show("statistics.mode", statistics.mode(data))
    show("statistics.pstdev (population)", statistics.pstdev(data))
    show("statistics.stdev (sample)", round(statistics.stdev(data), 4))
    show("statistics.variance (sample)", round(statistics.variance(data), 4))
    show("statistics.quantiles(n=4)", statistics.quantiles(data, n=4))

    # random module: NOT cryptographically secure; use secrets for that.
    random.seed(42)  # fixed seed -> reproducible results
    show("random.random()", round(random.random(), 4))
    show("random.randint(1, 6)", random.randint(1, 6))
    show("random.choice", random.choice(["a", "b", "c"]))
    show("random.sample(range(10), 3)", random.sample(range(10), 3))
    show("random.uniform(1, 2)", round(random.uniform(1, 2), 4))
    show("random.gauss(0, 1)", round(random.gauss(0, 1), 4))
    deck = list(range(5))
    random.shuffle(deck)  # shuffles in place and returns None
    show("shuffled", deck)
    show("random.choices weights", random.choices("ab", weights=[9, 1], k=5))

    # Formatting numbers for display.
    n = 1234567.891
    show("f'{n:,.2f}'", f"{n:,.2f}")
    show("f'{n:.3e}'", f"{n:.3e}")
    show("f'{0.256:.1%}'", f"{0.256:.1%}")
    show("f'{42:08d}'", f"{42:08d}")
    show("f'{255:#x}'", f"{255:#x}")
    show("f'{255:b}'", f"{255:b}")
    show("f'{5:+d}'", f"{5:+d}")


# ============================================================================
# s03  STRINGS
# ============================================================================

def s03_strings():
    banner("s03  Strings")

    # Strings can use single, double, or triple quotes. Triple quotes span lines.
    s1 = 'single'
    s2 = "double"
    s3 = """triple
quoted"""
    show("s1, s2", (s1, s2))
    show("s3 repr", repr(s3))

    # Raw strings ignore backslash escapes; great for regex and Windows paths.
    raw = r"C:\new\table"
    show("raw string", raw)

    # Strings are immutable; every "change" makes a new string.
    text = "  Hello, World  "

    # Indexing and slicing: s[start:stop:step]; stop is exclusive.
    s = "abcdefghij"
    show("s[0], s[-1]", (s[0], s[-1]))
    show("s[2:5]", s[2:5])
    show("s[:3], s[7:]", (s[:3], s[7:]))
    show("s[::2]", s[::2])
    show("s[::-1] (reverse)", s[::-1])

    # Whitespace and case methods.
    show("strip()", repr(text.strip()))
    show("lstrip() / rstrip()", (repr(text.lstrip()), repr(text.rstrip())))
    show("upper()", text.upper())
    show("lower()", text.lower())
    show("title()", "hello world".title())
    show("capitalize()", "hello world".capitalize())
    show("swapcase()", "Hello".swapcase())
    show("casefold() for comparisons", "Straße".casefold())

    # strip can take a set of characters to remove.
    show("'xxhixx'.strip('x')", "xxhixx".strip("x"))

    # Searching.
    t = "the quick brown fox jumps over the lazy dog"
    show("find('quick')", t.find("quick"))
    show("find('cat')  (-1 if missing)", t.find("cat"))
    show("index('fox')", t.index("fox"))
    show("rfind('the')", t.rfind("the"))
    show("count('the')", t.count("the"))
    show("startswith('the')", t.startswith("the"))
    show("endswith(('dog', 'cat'))", t.endswith(("dog", "cat")))
    show("'fox' in t", "fox" in t)

    # Replace returns a new string; count limits replacements.
    show("replace", t.replace("the", "THE"))
    show("replace count=1", t.replace("the", "THE", 1))

    # split / join are the workhorses of text processing.
    words = t.split()               # splits on any whitespace
    show("split()", words[:4])
    show("split(',')", "a,b,,c".split(","))
    show("split(',', 1)", "a,b,c".split(",", 1))
    show("rsplit('.', 1)", "archive.tar.gz".rsplit(".", 1))
    show("partition('=')", "key=value=more".partition("="))
    show("', '.join", ", ".join(["x", "y", "z"]))
    show("splitlines()", "line1\nline2\r\nline3".splitlines())

    # join needs strings; convert numbers first.
    show("join numbers", "-".join(str(n) for n in [1, 2, 3]))

    # Padding and alignment.
    show("ljust", repr("ab".ljust(6, ".")))
    show("rjust", repr("ab".rjust(6, ".")))
    show("center", repr("ab".center(6, "*")))
    show("zfill", "42".zfill(6))

    # Character class checks.
    show("'abc'.isalpha()", "abc".isalpha())
    show("'123'.isdigit()", "123".isdigit())
    show("'abc123'.isalnum()", "abc123".isalnum())
    show("'  '.isspace()", "  ".isspace())
    show("'ABC'.isupper()", "ABC".isupper())
    show("'abc'.islower()", "abc".islower())

    # f-strings: the modern way to format.
    name, score = "Ada", 93.456
    show("f-string", f"{name} scored {score:.1f}")
    show("f-string expression", f"{2 + 3 = }")
    show("f-string width/align", f"[{name:>8}] [{name:<8}] [{name:^8}]")
    show("f-string fill", f"[{name:*^9}]")
    show("f-string !r repr", f"{name!r}")
    show("f-string thousands", f"{1234567:,}")
    show("f-string nested width", f"[{name:>{8}}]")

    # Older formatting styles: str.format and % formatting.
    show("str.format", "{} is {} years".format("Bob", 30))
    show("str.format named", "{n} {a}".format(n="Bob", a=30))
    show("% formatting", "%s has %d items" % ("cart", 3))

    # Template strings are safe for user-provided templates.
    tpl = string.Template("Hello $who")
    show("Template", tpl.substitute(who="world"))

    # Encoding: str <-> bytes. Always specify encoding explicitly.
    raw_bytes = "héllo".encode("utf-8")
    show("encode utf-8", raw_bytes)
    show("decode", raw_bytes.decode("utf-8"))
    show("decode errors='replace'", b"abc\xff".decode("utf-8", errors="replace"))

    # ord/chr convert between characters and code points.
    show("ord('A'), chr(97)", (ord("A"), chr(97)))

    # str.translate with maketrans: fast character mapping/removal.
    table = str.maketrans("abc", "xyz", "!")
    show("translate", "aabbcc!!".translate(table))

    # Remove prefix / suffix (Python 3.9+).
    show("removeprefix", "test_file.py".removeprefix("test_"))
    show("removesuffix", "test_file.py".removesuffix(".py"))

    # textwrap: wrap and indent long text.
    long_text = "Python makes it easy to wrap long paragraphs of text to a fixed width."
    show("wrap", textwrap.wrap(long_text, width=30))
    show("shorten", textwrap.shorten(long_text, width=30, placeholder="..."))
    show("dedent", repr(textwrap.dedent("    indented\n    text")))

    # Building big strings: collect in a list and join once (faster than +=).
    parts = []
    for i in range(5):
        parts.append(f"row{i}")
    show("join parts", ",".join(parts))

    # io.StringIO acts like a file but lives in memory.
    buf = io.StringIO()
    buf.write("hello ")
    buf.write("buffer")
    show("StringIO value", buf.getvalue())

    # Comparing strings: use casefold for case-insensitive equality.
    show("case-insensitive equal", "Python".casefold() == "PYTHON".casefold())

    # Useful constants from the string module.
    show("string.ascii_lowercase", string.ascii_lowercase)
    show("string.digits", string.digits)
    show("string.punctuation", string.punctuation)

    # Multi-line strings with implicit concatenation inside parentheses.
    query = (
        "SELECT id, name "
        "FROM users "
        "WHERE active = 1"
    )
    show("implicit concat", query)

    # Reverse words, check palindrome, count characters.
    sentence = "never odd or even"
    show("reverse words", " ".join(sentence.split()[::-1]))
    cleaned = sentence.replace(" ", "")
    show("is palindrome", cleaned == cleaned[::-1])
    show("char counts (top 3)", Counter(cleaned).most_common(3))


# ============================================================================
# s04  LISTS
# ============================================================================

def s04_lists():
    banner("s04  Lists")

    # A list is an ordered, mutable sequence. Create with [] or list().
    fruits = ["apple", "banana", "cherry"]
    empty = []
    from_range = list(range(5))
    show("fruits", fruits)
    show("from range", from_range)

    # Indexing and slicing work like strings.
    show("fruits[0], fruits[-1]", (fruits[0], fruits[-1]))
    show("fruits[1:]", fruits[1:])
    show("fruits[::-1]", fruits[::-1])

    # append adds one item to the end; extend adds many; insert adds at an index.
    fruits.append("date")
    fruits.extend(["elderberry", "fig"])
    fruits.insert(1, "avocado")
    show("after append/extend/insert", fruits)

    # += on a list extends it in place; + creates a new list.
    combined = fruits + ["grape"]
    show("new list via +", combined[-2:])

    # remove deletes the first matching VALUE; pop removes by INDEX and returns it.
    fruits.remove("avocado")
    last = fruits.pop()
    first = fruits.pop(0)
    show("popped last, first", (last, first))

    # del removes by index or slice.
    nums = [10, 20, 30, 40, 50, 60]
    del nums[0]
    del nums[1:3]
    show("after del", nums)

    # clear empties a list in place.
    scratch = [1, 2, 3]
    scratch.clear()
    show("cleared", scratch)

    # Searching a list.
    letters = ["a", "b", "c", "b", "a"]
    show("index('b')", letters.index("b"))
    show("count('a')", letters.count("a"))
    show("'c' in letters", "c" in letters)

    # sort() sorts IN PLACE and returns None; sorted() returns a NEW list.
    data = [5, 2, 9, 1, 7]
    new_sorted = sorted(data)
    data.sort(reverse=True)
    show("sorted() copy", new_sorted)
    show("sort(reverse=True)", data)

    # key= lets you sort by any computed value.
    words = ["banana", "kiwi", "apple", "fig"]
    show("sort by length", sorted(words, key=len))
    show("sort by last letter", sorted(words, key=lambda w: w[-1]))
    show("sort case-insensitive", sorted(["b", "A", "c"], key=str.lower))

    # Sort by several keys: use a tuple as the key.
    people = [("Ann", 30), ("Bob", 25), ("Cy", 30), ("Di", 25)]
    show("by age desc then name", sorted(people, key=lambda p: (-p[1], p[0])))

    # reverse() flips in place; reversed() returns an iterator.
    r = [1, 2, 3]
    r.reverse()
    show("reverse()", r)
    show("list(reversed)", list(reversed([1, 2, 3])))

    # COPYING: assignment copies the reference, not the list!
    original = [1, 2, [3, 4]]
    alias = original
    shallow = original.copy()          # same as original[:] or list(original)
    deep = copy.deepcopy(original)
    original[2].append(99)
    show("alias sees change", alias[2])
    show("shallow sees nested change", shallow[2])
    show("deep does not", deep[2])

    # Common gotcha: [[0]*3]*3 repeats the SAME inner list.
    bad_grid = [[0] * 3] * 3
    bad_grid[0][0] = 1
    show("bad grid (shared rows)", bad_grid)
    good_grid = [[0] * 3 for _ in range(3)]
    good_grid[0][0] = 1
    show("good grid", good_grid)

    # Unpacking, enumerate, zip.
    pairs = ["x", "y", "z"]
    for i, ch in enumerate(pairs, start=1):
        show(f"enumerate {i}", ch)
    names = ["a", "b", "c"]
    scores = [1, 2, 3]
    show("zip", list(zip(names, scores)))
    show("dict(zip)", dict(zip(names, scores)))

    # zip stops at the shortest; zip_longest fills in.
    show("zip_longest", list(itertools.zip_longest([1, 2, 3], ["a"], fillvalue="-")))

    # Unzip with zip(*pairs).
    unzipped = list(zip(*[(1, "a"), (2, "b"), (3, "c")]))
    show("unzip", unzipped)

    # min, max, sum, len, any, all.
    vals = [4, 8, 15, 16, 23, 42]
    show("min/max/sum/len", (min(vals), max(vals), sum(vals), len(vals)))
    show("max by key", max(["aa", "b", "cccc"], key=len))

    # Slice assignment replaces part of a list.
    s = [0, 1, 2, 3, 4, 5]
    s[1:4] = ["a", "b"]
    show("slice assign", s)

    # Flatten a list of lists.
    nested = [[1, 2], [3], [4, 5, 6]]
    flat = [x for sub in nested for x in sub]
    show("flatten comprehension", flat)
    show("flatten chain", list(itertools.chain.from_iterable(nested)))

    # Remove duplicates while keeping order (dict keys preserve insertion order).
    dups = [3, 1, 3, 2, 1, 4]
    show("dedupe keep order", list(dict.fromkeys(dups)))

    # Split a list into chunks.
    big = list(range(10))
    chunks = [big[i:i + 3] for i in range(0, len(big), 3)]
    show("chunks of 3", chunks)

    # Rotate a list with slicing.
    rot = [1, 2, 3, 4, 5]
    show("rotate left 2", rot[2:] + rot[:2])

    # deque is a double-ended queue with fast appends/pops at both ends.
    dq = deque([1, 2, 3], maxlen=4)
    dq.appendleft(0)
    dq.append(4)       # maxlen=4 drops the item from the opposite end
    dq.rotate(1)
    show("deque", dq)

    # heapq: a priority queue (smallest item first).
    heap = []
    for v in [5, 1, 8, 3]:
        heapq.heappush(heap, v)
    show("heappop smallest", heapq.heappop(heap))
    show("nlargest(2)", heapq.nlargest(2, [5, 1, 8, 3]))
    show("nsmallest(2)", heapq.nsmallest(2, [5, 1, 8, 3]))

    # bisect: binary search in a SORTED list.
    sorted_nums = [1, 3, 5, 7, 9]
    show("bisect_left(5)", bisect.bisect_left(sorted_nums, 5))
    bisect.insort(sorted_nums, 6)
    show("after insort(6)", sorted_nums)

    # Lists as stacks (LIFO) and queues (use deque for FIFO).
    stack = []
    stack.append("a")
    stack.append("b")
    show("stack pop", stack.pop())
    queue = deque(["a", "b"])
    show("queue popleft", queue.popleft())

    # Sum of lists of lists / matrix transpose.
    matrix = [[1, 2, 3], [4, 5, 6]]
    transposed = [list(row) for row in zip(*matrix)]
    show("transpose", transposed)

    # Check if a list is sorted.
    show("is sorted", all(a <= b for a, b in zip(vals, vals[1:])))

    # Find an item with next() and a generator; provide a default.
    found = next((v for v in vals if v > 15), None)
    show("first > 15", found)

    # Use None-safe default for mutable arguments (see s10 for the trap).
    show("list of lists len", len(nested))


# ============================================================================
# s05  TUPLES AND NAMEDTUPLES
# ============================================================================

def s05_tuples():
    banner("s05  Tuples and namedtuples")

    # A tuple is an ordered, IMMUTABLE sequence. Parentheses are optional.
    plays = ("Hamlet", "Macbeth", "Romeo and Juliet", "King Lear")
    point = 3, 4
    show("plays", plays)
    show("point", point)

    # A one-item tuple needs a trailing comma.
    single = ("only",)
    not_a_tuple = ("only")
    show("single", single)
    show("not a tuple", type(not_a_tuple))

    # Empty tuple.
    empty = ()
    show("empty", empty)

    # Indexing, slicing, len, count, index all work.
    show("plays[0]", plays[0])
    show("plays[-2:]", plays[-2:])
    show("len", len(plays))
    show("index('Macbeth')", plays.index("Macbeth"))
    show("count", (1, 2, 2, 3).count(2))

    # Immutability: item assignment raises TypeError.
    try:
        plays[0] = "Othello"
    except TypeError as err:
        show("assignment error", err)

    # A tuple CAN contain mutable objects, and those can change.
    box = ("label", [1, 2])
    box[1].append(3)
    show("mutable inside tuple", box)

    # Unpacking is the most common use of tuples.
    x, y = point
    show("x, y", (x, y))
    first, *rest = plays
    show("first, rest", (first, rest))

    # Functions "return multiple values" by returning a tuple.
    def min_max(values):
        return min(values), max(values)
    lo, hi = min_max([4, 2, 9])
    show("min_max", (lo, hi))

    # Tuples are hashable (if their contents are), so they can be dict keys / set items.
    grid = {(0, 0): "origin", (1, 2): "point"}
    show("tuple key", grid[(1, 2)])

    # Concatenate and repeat.
    show("concat", (1, 2) + (3,))
    show("repeat", ("ab",) * 3)

    # Comparison is lexicographic.
    show("(1, 2) < (1, 3)", (1, 2) < (1, 3))

    # Convert between list and tuple.
    show("tuple(list)", tuple([1, 2, 3]))
    show("list(tuple)", list((1, 2, 3)))

    # namedtuple: tuple with named fields (readable and lightweight).
    Trade = namedtuple("Trade", ["symbol", "qty", "price"])
    t = Trade("AAPL", 10, 190.5)
    show("namedtuple", t)
    show("t.symbol, t.qty", (t.symbol, t.qty))
    show("t[2]", t[2])

    # _replace makes a modified copy; _asdict converts to a dict.
    t2 = t._replace(qty=25)
    show("_replace", t2)
    show("_asdict", t2._asdict())
    show("_fields", Trade._fields)

    # namedtuple with defaults.
    Config = namedtuple("Config", ["host", "port"], defaults=["localhost", 3306])
    show("defaults", Config())

    # typing.NamedTuple is the class-based, type-annotated version.
    class Bar(typing.NamedTuple):
        date: str
        close: float
        volume: int = 0

    b = Bar("2024-01-02", 101.25)
    show("typing.NamedTuple", b)
    show("b.close", b.close)

    # Swap values using tuples.
    a, c = 1, 2
    a, c = c, a
    show("swapped", (a, c))

    # Tuples are slightly faster and smaller than lists for fixed data.
    show("sys.getsizeof tuple vs list", (sys.getsizeof((1, 2, 3)), sys.getsizeof([1, 2, 3])))

    # Sorting tuples sorts by first element, then second, and so on.
    rows = [("b", 2), ("a", 2), ("c", 1)]
    show("sorted tuples", sorted(rows))
    show("sorted by 2nd then 1st", sorted(rows, key=operator.itemgetter(1, 0)))


# ============================================================================
# s06  SETS
# ============================================================================

def s06_sets():
    banner("s06  Sets")

    # A set is an unordered collection of UNIQUE, hashable items.
    a_set = {1, 2}
    show("a_set", a_set)

    # An empty set must use set(); {} creates an empty dict.
    empty_set = set()
    empty_dict = {}
    show("types", (type(empty_set), type(empty_dict)))

    # Build a set from any iterable; duplicates vanish.
    letters = set("mississippi")
    show("set('mississippi')", sorted(letters))
    show("dedupe list via set", sorted(set([3, 1, 3, 2, 1])))

    # add one item; update with many; discard (no error) vs remove (KeyError).
    s = {1, 2, 3}
    s.add(4)
    s.update([5, 6], {7})
    s.discard(99)         # silently ignored
    s.remove(7)           # raises KeyError if missing
    show("after add/update/remove", sorted(s))

    # pop removes and returns an ARBITRARY item.
    p = {10}
    show("pop", p.pop())

    # Membership tests are O(1) on average: very fast compared with lists.
    show("3 in s", 3 in s)

    # Set algebra: union, intersection, difference, symmetric difference.
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    show("a | b  union", a | b)
    show("a & b  intersection", a & b)
    show("a - b  difference", a - b)
    show("a ^ b  symmetric diff", a ^ b)
    show("a.union(b)", a.union(b))
    show("a.intersection(b)", a.intersection(b))

    # Subset / superset / disjoint tests.
    show("{1,2} <= a (subset)", {1, 2} <= a)
    show("a >= {1,2} (superset)", a >= {1, 2})
    show("a.isdisjoint({9})", a.isdisjoint({9}))

    # In-place versions: |=, &=, -=, ^=.
    c = {1, 2, 3}
    c |= {4}
    c &= {2, 3, 4}
    c -= {4}
    show("in-place ops", c)

    # Set comprehension.
    squares = {n * n for n in range(-3, 4)}
    show("set comprehension", sorted(squares))

    # Set elements must be hashable: tuples yes, lists no.
    try:
        bad = {[1, 2]}
    except TypeError as err:
        show("list in set error", err)
    ok = {(1, 2), (3, 4)}
    show("tuples in set", sorted(ok))

    # frozenset is an immutable, hashable set (usable as dict key / set member).
    fs = frozenset([1, 2, 3])
    show("frozenset", fs)
    show("set of frozensets", {fs, frozenset([4])} is not None)

    # Practical use: find what is new / missing between two collections.
    yesterday = {"AAPL", "MSFT", "TSLA"}
    today = {"AAPL", "MSFT", "NVDA"}
    show("added", today - yesterday)
    show("removed", yesterday - today)
    show("unchanged", today & yesterday)

    # Practical use: unique values, order not preserved. To keep order, use dict.fromkeys.
    seen = set()
    ordered_unique = []
    for item in [3, 1, 3, 2, 1]:
        if item not in seen:
            seen.add(item)
            ordered_unique.append(item)
    show("ordered unique", ordered_unique)

    # Practical use: detect duplicates.
    items = ["a", "b", "a", "c", "b"]
    dups = {x for x in items if items.count(x) > 1}
    show("duplicates", sorted(dups))


# ============================================================================
# s07  DICTIONARIES AND COLLECTIONS
# ============================================================================

def s07_dicts():
    banner("s07  Dictionaries and collections")

    # A dict maps keys to values. Keys must be hashable. Insertion order is kept.
    stock = {"symbol": "AAPL", "price": 190.5, "shares": 10}
    show("stock", stock)

    # Other ways to create dicts.
    d1 = dict(a=1, b=2)
    d2 = dict([("a", 1), ("b", 2)])
    d3 = dict.fromkeys(["x", "y"], 0)
    show("dict(a=1, b=2)", d1)
    show("from pairs", d2)
    show("fromkeys", d3)

    # Reading values: [] raises KeyError; get() returns a default.
    show("stock['symbol']", stock["symbol"])
    show("get missing", stock.get("sector"))
    show("get with default", stock.get("sector", "unknown"))

    # Setting / updating.
    stock["sector"] = "Tech"
    stock["price"] = 191.0
    show("after set", stock)

    # setdefault gets a value, inserting a default if the key is missing.
    cache = {}
    cache.setdefault("hits", 0)
    cache["hits"] += 1
    show("setdefault", cache)

    # update merges another dict (or pairs) in place.
    stock.update({"shares": 15, "exchange": "NASDAQ"})
    show("after update", stock)

    # Merge operators (Python 3.9+): | creates new; |= updates in place.
    merged = {"a": 1} | {"b": 2} | {"a": 99}
    show("merge with |", merged)

    # Removing items.
    removed = stock.pop("exchange")
    missing = stock.pop("nope", None)
    del stock["sector"]
    show("popped / missing", (removed, missing))
    show("popitem (last inserted)", {"k": 1, "j": 2}.popitem())

    # Membership checks keys.
    show("'symbol' in stock", "symbol" in stock)

    # Iterating: keys, values, items.
    for k in stock:
        show(f"key {k}", stock[k])
    show("keys", list(stock.keys()))
    show("values", list(stock.values()))
    show("items", list(stock.items()))
    for key, value in stock.items():
        show(f"item {key}", value)

    # Dict comprehension.
    squares = {n: n * n for n in range(5)}
    show("dict comprehension", squares)

    # Invert a dict (values must be unique and hashable).
    show("inverted", {v: k for k, v in squares.items()})

    # Filter a dict.
    big = {k: v for k, v in squares.items() if v > 3}
    show("filtered", big)

    # Sort a dict by value or by key (returns a new dict).
    scores = {"ann": 90, "bob": 72, "cy": 85}
    by_value = dict(sorted(scores.items(), key=lambda kv: kv[1], reverse=True))
    show("sorted by value", by_value)
    show("max key by value", max(scores, key=scores.get))

    # Nested dicts: safe access with chained get().
    config = {"db": {"host": "localhost", "port": 3306}}
    show("nested", config["db"]["port"])
    show("safe nested", config.get("cache", {}).get("ttl", 60))

    # Copy: dict.copy() is shallow; deepcopy for nested structures.
    shallow = config.copy()
    deep = copy.deepcopy(config)
    config["db"]["port"] = 3307
    show("shallow sees change", shallow["db"]["port"])
    show("deep keeps old", deep["db"]["port"])

    # Dict views reflect changes and support set operations.
    k1 = {"a": 1, "b": 2}.keys()
    k2 = {"b": 3, "c": 4}.keys()
    show("keys intersection", k1 & k2)

    # defaultdict: missing keys are created automatically.
    groups = defaultdict(list)
    for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
        groups[word[0]].append(word)
    show("defaultdict(list)", dict(groups))

    counts = defaultdict(int)
    for ch in "hello world":
        counts[ch] += 1
    show("defaultdict(int)", dict(counts))

    # defaultdict with a lambda for a custom default.
    prices = defaultdict(lambda: Decimal("0"))
    prices["AAPL"] += Decimal("1.5")
    show("defaultdict lambda", dict(prices))

    # Counter: count things quickly.
    c = Counter("abracadabra")
    show("Counter", c)
    show("most_common(2)", c.most_common(2))
    show("c['z'] missing is 0", c["z"])
    c.update("aaa")
    show("after update", c["a"])
    show("Counter arithmetic", Counter("aab") + Counter("abc"))
    show("elements()", sorted(Counter(a=2, b=1).elements()))
    show("total()", c.total())

    # OrderedDict: remembers order (plain dicts do too) but has move_to_end.
    od = OrderedDict(a=1, b=2, c=3)
    od.move_to_end("a")
    show("OrderedDict move_to_end", list(od))

    # ChainMap: look up keys across several dicts (e.g. cli args > env > defaults).
    defaults = {"color": "red", "user": "guest"}
    overrides = {"user": "admin"}
    cm = ChainMap(overrides, defaults)
    show("ChainMap user", cm["user"])
    show("ChainMap color", cm["color"])

    # Group rows into a dict of lists: a very common data-mining pattern.
    rows = [
        {"sector": "Tech", "ticker": "AAPL"},
        {"sector": "Tech", "ticker": "MSFT"},
        {"sector": "Energy", "ticker": "XOM"},
    ]
    by_sector = defaultdict(list)
    for row in rows:
        by_sector[row["sector"]].append(row["ticker"])
    show("grouped", dict(by_sector))

    # Convert a list of dicts to columns and back.
    columns = {key: [r[key] for r in rows] for key in rows[0]}
    show("to columns", columns)

    # JSON round trip: dict <-> string.
    as_text = json.dumps({"a": 1, "b": [1, 2, 3]}, indent=None, sort_keys=True)
    show("json.dumps", as_text)
    show("json.loads", json.loads(as_text))

    # Dict unpacking into function keyword arguments.
    def describe(symbol, price, shares=0):
        return f"{symbol}: {shares} @ {price}"
    show("**kwargs unpack", describe(**{"symbol": "AAPL", "price": 190, "shares": 3}))

    # TypeError: unhashable keys.
    try:
        bad = {[1, 2]: "x"}
    except TypeError as err:
        show("unhashable key", err)

    # types.MappingProxyType makes a read-only view of a dict.
    import types
    ro = types.MappingProxyType({"a": 1})
    show("read-only view", ro["a"])


# ============================================================================
# s08  CONTROL FLOW
# ============================================================================

def s08_control_flow():
    banner("s08  Control flow: if / loops / match")

    # if / elif / else: indentation defines the block.
    temp = 72
    if temp > 85:
        verdict = "hot"
    elif temp > 60:
        verdict = "nice"
    else:
        verdict = "cold"
    show("if/elif/else", verdict)

    # Combine conditions with and / or / not; parentheses clarify intent.
    month, day = 12, 25
    if (month == 12 and day == 25) or not (month < 12):
        show("compound condition", "holiday")

    # Truthiness: test containers directly instead of comparing len() to 0.
    items = []
    if not items:
        show("empty list is falsy", True)

    # for loops iterate over any iterable.
    for ch in "abc":
        show("for char", ch)

    # range(start, stop, step): stop is exclusive.
    show("range(5)", list(range(5)))
    show("range(2, 10, 3)", list(range(2, 10, 3)))
    show("range(5, 0, -2)", list(range(5, 0, -2)))

    # enumerate gives (index, item); start= sets the first index.
    for idx, color in enumerate(["red", "green"], start=1):
        show(f"enumerate {idx}", color)

    # zip walks several iterables in parallel.
    for sym, px in zip(["AAPL", "MSFT"], [190.1, 410.2]):
        show(f"zip {sym}", px)

    # while loops repeat while a condition is true.
    n = 3
    while n > 0:
        show("while n", n)
        n -= 1

    # break exits the loop; continue skips to the next iteration.
    for i in range(10):
        if i % 2 == 0:
            continue
        if i > 6:
            break
        show("odd < 7", i)

    # for/else: the else block runs only if the loop did NOT break.
    for i in range(2, 10):
        if i == 11:
            break
    else:
        show("for-else ran", "no break occurred")

    # Search pattern using for/else.
    target = 7
    for i in [1, 3, 5]:
        if i == target:
            show("found", i)
            break
    else:
        show("not found", target)

    # while True with break is the standard "loop until done" idiom.
    attempts = 0
    while True:
        attempts += 1
        if attempts >= 3:
            break
    show("attempts", attempts)

    # Nested loops: use a function or flag to break out of both.
    found = None
    for r in range(3):
        for c in range(3):
            if r * c == 4:
                found = (r, c)
                break
        if found:
            break
    show("nested break", found)

    # pass is a do-nothing placeholder.
    for _ in range(1):
        pass

    # Looping over a dict.
    prices = {"AAPL": 190, "MSFT": 410}
    for symbol, price in prices.items():
        show(f"dict item {symbol}", price)

    # Looping in reverse and sorted order.
    for v in reversed([1, 2, 3]):
        show("reversed", v)
    for v in sorted({"b": 1, "a": 2}):
        show("sorted keys", v)

    # Modifying a list while looping over it is a bug; loop over a copy.
    data = [1, 2, 3, 4, 5, 6]
    for v in data[:]:
        if v % 2 == 0:
            data.remove(v)
    show("filtered copy loop", data)

    # match/case: structural pattern matching (Python 3.10+).
    def classify(value):
        match value:
            case 0:
                return "zero"
            case int() if value < 0:
                return "negative int"
            case int():
                return "positive int"
            case str() as s if s.startswith("#"):
                return "comment"
            case str():
                return "string"
            case [x, y]:
                return f"pair {x},{y}"
            case [first, *rest]:
                return f"list starting {first} with {len(rest)} more"
            case {"type": "trade", "symbol": sym}:
                return f"trade of {sym}"
            case None:
                return "nothing"
            case _:
                return "other"

    for sample in [0, -4, 9, "#hi", "text", [1, 2], [1, 2, 3, 4],
                   {"type": "trade", "symbol": "AAPL"}, None, 3.5]:
        show(f"match {sample!r}", classify(sample))

    # match with OR patterns and constants.
    def http_status(code):
        match code:
            case 200 | 201 | 204:
                return "success"
            case 301 | 302:
                return "redirect"
            case 404:
                return "not found"
            case 429:
                return "rate limited"
            case code if 500 <= code < 600:
                return "server error"
            case _:
                return "unknown"
    show("http 429", http_status(429))
    show("http 503", http_status(503))

    # Retry loop pattern with backoff (no real network here).
    def flaky(attempt):
        if attempt < 3:
            raise ConnectionError("temporary failure")
        return "ok"

    for attempt in range(1, 6):
        try:
            result = flaky(attempt)
            show("retry succeeded on", attempt)
            break
        except ConnectionError:
            time.sleep(0.01 * 2 ** attempt)  # exponential backoff
    else:
        show("retry", "gave up")

    # Simple FizzBuzz to practice conditions.
    out = []
    for i in range(1, 16):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    show("fizzbuzz", " ".join(out))


# ============================================================================
# s09  COMPREHENSIONS AND GENERATORS
# ============================================================================

def s09_comprehensions_generators():
    banner("s09  Comprehensions and generators")

    # List comprehension: [expression for item in iterable if condition].
    squares = [n * n for n in range(8)]
    evens = [n for n in range(10) if n % 2 == 0]
    show("squares", squares)
    show("evens", evens)

    # Conditional expression inside a comprehension (if/else goes BEFORE for).
    labels = ["even" if n % 2 == 0 else "odd" for n in range(4)]
    show("if/else expression", labels)

    # Nested loops in a comprehension read left to right.
    pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
    show("pairs", pairs)

    # Dict and set comprehensions.
    lengths = {w: len(w) for w in ["apple", "fig", "banana"]}
    unique_lengths = {len(w) for w in ["apple", "fig", "banana", "kiwi"]}
    show("dict comp", lengths)
    show("set comp", unique_lengths)

    # Generator expression: lazy, uses almost no memory. Note the parentheses.
    total = sum(n * n for n in range(1_000_000))
    show("sum of squares (lazy)", total)
    gen = (n * 2 for n in range(3))
    show("generator object", type(gen).__name__)
    show("next(gen)", next(gen))
    show("rest of gen", list(gen))

    # A generator is exhausted after one pass.
    g = (x for x in range(3))
    show("first pass", list(g))
    show("second pass (empty)", list(g))

    # Generator function: uses yield to produce values one at a time.
    def countdown(n):
        while n > 0:
            yield n
            n -= 1

    show("countdown", list(countdown(5)))

    # Infinite generators are fine as long as you stop consuming.
    def naturals(start=1):
        n = start
        while True:
            yield n
            n += 1

    show("islice of infinite", list(itertools.islice(naturals(), 5)))

    # yield from delegates to another iterable/generator.
    def chain_two(a, b):
        yield from a
        yield from b

    show("yield from", list(chain_two([1, 2], "ab")))

    # Fibonacci generator.
    def fib():
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b

    show("fibonacci", list(itertools.islice(fib(), 10)))

    # Generators can receive values with send().
    def running_average():
        total, count, avg = 0.0, 0, None
        while True:
            value = yield avg
            total += value
            count += 1
            avg = total / count

    ra = running_average()
    next(ra)                      # prime the generator
    ra.send(10)
    show("running average after 10, 20", ra.send(20))

    # Process big files lazily: read, filter, transform in a pipeline.
    lines = ["# header", "AAPL,190", "", "MSFT,410", "# comment", "TSLA,250"]
    non_comments = (ln for ln in lines if ln and not ln.startswith("#"))
    parsed = (ln.split(",") for ln in non_comments)
    typed = ((sym, float(px)) for sym, px in parsed)
    show("generator pipeline", list(typed))

    # map / filter return lazy iterators; comprehensions are usually clearer.
    show("map", list(map(str.upper, ["a", "b"])))
    show("filter", list(filter(lambda n: n > 2, [1, 2, 3, 4])))
    show("map with two iterables", list(map(operator.add, [1, 2], [10, 20])))

    # Reading in batches from any iterable.
    def batched(iterable, size):
        it = iter(iterable)
        while batch := list(itertools.islice(it, size)):
            yield batch

    show("batched", list(batched(range(7), 3)))

    # Sliding window using deque.
    def sliding(iterable, n):
        window = deque(maxlen=n)
        for item in iterable:
            window.append(item)
            if len(window) == n:
                yield tuple(window)

    show("sliding window 3", list(sliding([1, 2, 3, 4, 5], 3)))

    # Memory comparison between list and generator.
    big_list = [n for n in range(100_000)]
    big_gen = (n for n in range(100_000))
    show("list vs generator bytes", (sys.getsizeof(big_list), sys.getsizeof(big_gen)))


# ============================================================================
# s10  FUNCTIONS
# ============================================================================

def s10_functions():
    banner("s10  Functions, lambdas, closures, decorators")

    # Define with def. A docstring documents what the function does.
    def greet(name):
        """Return a greeting for the given name."""
        return f"Hello, {name}!"

    show("greet", greet("Ada"))
    show("__doc__", greet.__doc__)

    # Default argument values. Parameters with defaults go after those without.
    def power(base, exponent=2):
        return base ** exponent

    show("power(3)", power(3))
    show("power(3, 3)", power(3, 3))
    show("power(exponent=4, base=2)", power(exponent=4, base=2))

    # TRAP: never use a mutable default (list/dict); it is shared across calls.
    def bad_append(item, bucket=[]):
        bucket.append(item)
        return bucket

    bad_append(1)
    show("mutable default trap", bad_append(2))

    # Fix: default to None and create a new object inside.
    def good_append(item, bucket=None):
        if bucket is None:
            bucket = []
        bucket.append(item)
        return bucket

    good_append(1)
    show("fixed", good_append(2))

    # *args collects extra positional args into a tuple.
    def total(*numbers):
        return sum(numbers)

    show("*args", total(1, 2, 3, 4))

    # **kwargs collects extra keyword args into a dict.
    def build_query(table, **filters):
        clauses = [f"{k}=%s" for k in filters]
        return f"SELECT * FROM {table} WHERE " + " AND ".join(clauses), list(filters.values())

    show("**kwargs", build_query("trades", symbol="AAPL", side="BUY"))

    # Keyword-only (after *) and positional-only (before /) parameters.
    def connect(host, /, port, *, timeout=5):
        return (host, port, timeout)

    show("positional/keyword-only", connect("db", 3306, timeout=10))

    # Unpack sequences/dicts into a call with * and **.
    args = (2, 5)
    kwargs = {"exponent": 3}
    show("power(*args)", power(*args))
    show("power(3, **kwargs)", power(3, **kwargs))

    # Return multiple values as a tuple; return None is the default.
    def stats(values):
        return min(values), max(values), sum(values) / len(values)

    lo, hi, avg = stats([2, 4, 9])
    show("stats", (lo, hi, avg))

    # Type hints document intent; Python does not enforce them at runtime.
    def scale(values: list[float], factor: float = 1.0) -> list[float]:
        return [v * factor for v in values]

    show("type hints", scale([1.0, 2.0], 2.5))

    # Optional / union types.
    def find_user(user_id: int) -> Optional[str]:
        return {1: "ada"}.get(user_id)

    show("Optional return", (find_user(1), find_user(2)))

    # lambda: a small anonymous function; best as a short sort key.
    square = lambda x: x * x
    show("lambda", square(7))
    show("lambda sort key", sorted([(1, "b"), (2, "a")], key=lambda t: t[1]))

    # Functions are first-class objects: pass them around.
    def apply(func, value):
        return func(value)

    show("apply(str.upper)", apply(str.upper, "abc"))
    show("apply(len)", apply(len, [1, 2, 3]))

    # Closures: inner functions remember variables from the enclosing scope.
    def make_multiplier(factor):
        def multiply(x):
            return x * factor
        return multiply

    triple = make_multiplier(3)
    show("closure", triple(10))

    # nonlocal lets an inner function rebind an outer variable.
    def make_counter():
        count = 0

        def increment():
            nonlocal count
            count += 1
            return count
        return increment

    counter = make_counter()
    counter()
    show("counter()", counter())

    # Scope rules: LEGB (Local, Enclosing, Global, Built-in).
    global_name = "outer"

    def shadow():
        global_name = "inner"      # new local variable
        return global_name

    show("shadow()", shadow())
    show("outer unchanged", global_name)

    # Recursion: a function that calls itself. Python limits depth (~1000).
    def factorial(n):
        return 1 if n <= 1 else n * factorial(n - 1)

    show("factorial(10)", factorial(10))
    show("recursion limit", sys.getrecursionlimit())

    # functools.lru_cache memoizes results (great for recursion).
    @functools.lru_cache(maxsize=None)
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    show("fib(80) cached", fib(80))
    show("cache info", fib.cache_info())

    # Decorators wrap a function to add behavior.
    def timed(func):
        @functools.wraps(func)          # keeps the original name and docstring
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            elapsed = time.perf_counter() - start
            show(f"timed {func.__name__}", f"{elapsed * 1000:.3f} ms")
            return result
        return wrapper

    @timed
    def slow_sum(n):
        return sum(range(n))

    show("decorated result", slow_sum(100_000))

    # Decorator with arguments: a function that returns a decorator.
    def retry(times=3, exceptions=(Exception,)):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                last_error = None
                for attempt in range(1, times + 1):
                    try:
                        return func(*args, **kwargs)
                    except exceptions as err:
                        last_error = err
                        time.sleep(0.001)
                raise last_error
            return wrapper
        return decorator

    state = {"calls": 0}

    @retry(times=3, exceptions=(ValueError,))
    def unstable():
        state["calls"] += 1
        if state["calls"] < 3:
            raise ValueError("not yet")
        return "success"

    show("retry decorator", (unstable(), state["calls"]))

    # functools.partial pre-fills some arguments.
    cube = functools.partial(power, exponent=3)
    show("partial", cube(4))

    # functools.reduce folds a sequence into one value.
    show("reduce product", functools.reduce(operator.mul, [1, 2, 3, 4, 5]))

    # Generators of functions: dispatch table instead of long if/elif.
    operations = {
        "add": operator.add,
        "sub": operator.sub,
        "mul": operator.mul,
        "div": operator.truediv,
    }
    show("dispatch table", operations["mul"](6, 7))

    # Docstring styles: summary line, blank line, details.
    def compound(principal, rate, years):
        """Return future value with annual compounding.

        Args:
            principal: starting amount.
            rate: annual rate as a decimal (0.05 for 5%).
            years: number of years.
        """
        return principal * (1 + rate) ** years

    show("compound", round(compound(1000, 0.05, 10), 2))

    # Functions can have attributes and be introspected.
    compound.calls = 0
    show("function name / attr", (compound.__name__, compound.calls))
    show("callable(len)", callable(len))

    # Higher-order: sort and group with key functions.
    words = ["apple", "Banana", "cherry", "date"]
    show("sorted key=str.lower", sorted(words, key=str.lower))
    show("max key=len", max(words, key=len))


# ============================================================================
# s11  CLASSES
# ============================================================================

def s11_classes():
    banner("s11  Classes, dataclasses, enums, ABCs")

    # A class bundles data (attributes) and behavior (methods).
    class Account:
        # Class attribute: shared by all instances.
        bank = "PyBank"

        # __init__ runs when you create an instance; self is the instance.
        def __init__(self, owner, balance=0):
            self.owner = owner
            self._balance = balance      # leading underscore: "internal"

        # A regular method.
        def deposit(self, amount):
            if amount <= 0:
                raise ValueError("deposit must be positive")
            self._balance += amount
            return self._balance

        # property: access like an attribute, but run code.
        @property
        def balance(self):
            return self._balance

        # Setter lets you validate assignments.
        @balance.setter
        def balance(self, value):
            if value < 0:
                raise ValueError("balance cannot be negative")
            self._balance = value

        # __repr__ is for developers; __str__ is for end users.
        def __repr__(self):
            return f"Account(owner={self.owner!r}, balance={self._balance})"

        def __str__(self):
            return f"{self.owner}: ${self._balance:,.2f}"

        # classmethod gets the class; handy for alternate constructors.
        @classmethod
        def from_string(cls, text):
            owner, balance = text.split(":")
            return cls(owner, float(balance))

        # staticmethod gets neither self nor cls: a namespaced plain function.
        @staticmethod
        def is_valid_amount(amount):
            return amount > 0

    acct = Account("Ada", 100)
    acct.deposit(50)
    show("repr", repr(acct))
    show("str", str(acct))
    show("property", acct.balance)
    acct.balance = 500
    show("setter", acct.balance)
    show("classmethod", Account.from_string("Bob:25.5"))
    show("staticmethod", Account.is_valid_amount(-1))
    show("class attribute", Account.bank)
    show("vars(acct)", vars(acct))

    # Inheritance: a subclass reuses and extends a parent class.
    class Savings(Account):
        def __init__(self, owner, balance=0, rate=0.02):
            super().__init__(owner, balance)    # call the parent constructor
            self.rate = rate

        def add_interest(self):
            self._balance *= 1 + self.rate
            return self._balance

        # Override a parent method.
        def __str__(self):
            return super().__str__() + f" (rate {self.rate:.1%})"

    sv = Savings("Cy", 1000, 0.05)
    sv.add_interest()
    show("subclass", str(sv))
    show("isinstance", (isinstance(sv, Account), isinstance(acct, Savings)))
    show("issubclass", issubclass(Savings, Account))
    show("MRO", [c.__name__ for c in Savings.__mro__])

    # Dunder (magic) methods let objects work with operators and built-ins.
    class Vector:
        def __init__(self, x, y):
            self.x, self.y = x, y

        def __add__(self, other):
            return Vector(self.x + other.x, self.y + other.y)

        def __mul__(self, k):
            return Vector(self.x * k, self.y * k)

        def __eq__(self, other):
            return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

        def __hash__(self):
            return hash((self.x, self.y))

        def __abs__(self):
            return math.hypot(self.x, self.y)

        def __len__(self):
            return 2

        def __iter__(self):
            yield self.x
            yield self.y

        def __getitem__(self, i):
            return (self.x, self.y)[i]

        def __bool__(self):
            return bool(self.x or self.y)

        def __repr__(self):
            return f"Vector({self.x}, {self.y})"

    v = Vector(1, 2) + Vector(3, 4)
    show("__add__", v)
    show("__mul__", v * 2)
    show("__abs__", abs(Vector(3, 4)))
    show("__eq__", Vector(1, 1) == Vector(1, 1))
    show("__iter__ unpack", tuple(v))
    show("__getitem__", v[0])
    show("__len__", len(v))
    show("set of vectors", len({Vector(1, 1), Vector(1, 1)}))

    # __slots__ fixes the attributes, saving memory for millions of objects.
    class Tick:
        __slots__ = ("symbol", "price")

        def __init__(self, symbol, price):
            self.symbol = symbol
            self.price = price

    tick = Tick("AAPL", 190.1)
    show("slots tick", (tick.symbol, tick.price))

    # dataclass: auto-generates __init__, __repr__, __eq__ from annotations.
    @dataclass
    class Position:
        symbol: str
        qty: int
        cost: float = 0.0
        tags: list = field(default_factory=list)   # mutable default needs a factory

        def value(self, price):
            return self.qty * price

    pos = Position("AAPL", 10, 150.0)
    pos.tags.append("core")
    show("dataclass", pos)
    show("value()", pos.value(190))
    show("asdict", asdict(pos))
    show("astuple", astuple(pos))
    show("dataclass eq", Position("X", 1) == Position("X", 1))

    # frozen=True makes instances immutable (and hashable); order=True adds sorting.
    @dataclass(frozen=True, order=True)
    class Version:
        major: int
        minor: int = 0

    show("frozen/order", sorted([Version(1, 2), Version(1, 0), Version(0, 9)]))
    try:
        Version(1, 0).major = 5
    except Exception as err:
        show("frozen assign error", type(err).__name__)

    # __post_init__ runs after the generated __init__ (derived fields, validation).
    @dataclass
    class Order:
        symbol: str
        qty: int
        price: float
        notional: float = field(init=False)

        def __post_init__(self):
            if self.qty <= 0:
                raise ValueError("qty must be positive")
            self.notional = self.qty * self.price

    show("post_init", Order("MSFT", 5, 410.0))

    # Enums: named constants with identity and iteration.
    class Side(enum.Enum):
        BUY = "buy"
        SELL = "sell"

    show("Enum member", Side.BUY)
    show("Enum value / name", (Side.BUY.value, Side.BUY.name))
    show("lookup by value", Side("sell"))
    show("lookup by name", Side["BUY"])
    show("iterate enum", [s.name for s in Side])

    # IntEnum members behave like ints; Flag allows combining options.
    class Level(enum.IntEnum):
        LOW = 1
        HIGH = 3

    show("IntEnum compare", Level.HIGH > Level.LOW)

    class Perm(enum.Flag):
        READ = enum.auto()
        WRITE = enum.auto()

    show("Flag combine", Perm.READ | Perm.WRITE)

    # Abstract base classes force subclasses to implement certain methods.
    class Strategy(abc.ABC):
        @abc.abstractmethod
        def signal(self, prices):
            """Return 'buy', 'sell', or 'hold'."""

    class MomentumStrategy(Strategy):
        def signal(self, prices):
            return "buy" if prices[-1] > prices[0] else "sell"

    try:
        Strategy()
    except TypeError as err:
        show("ABC instantiate error", "cannot instantiate abstract class")
    show("concrete strategy", MomentumStrategy().signal([1, 2, 3]))

    # Composition: "has-a" is often better than "is-a".
    class Portfolio:
        def __init__(self):
            self.positions = []

        def add(self, position):
            self.positions.append(position)
            return self

        def total(self, prices):
            return sum(p.value(prices[p.symbol]) for p in self.positions)

    pf = Portfolio().add(Position("AAPL", 10)).add(Position("MSFT", 5))
    show("composition total", pf.total({"AAPL": 190, "MSFT": 410}))

    # Class with __call__ behaves like a function that keeps state.
    class Counter2:
        def __init__(self):
            self.n = 0

        def __call__(self):
            self.n += 1
            return self.n

    c2 = Counter2()
    c2()
    show("__call__", c2())

    # Class-level registries and __init_subclass__ for plugin patterns.
    class Plugin:
        registry = {}

        def __init_subclass__(cls, **kwargs):
            super().__init_subclass__(**kwargs)
            Plugin.registry[cls.__name__] = cls

    class CsvPlugin(Plugin):
        pass

    class JsonPlugin(Plugin):
        pass

    show("plugin registry", sorted(Plugin.registry))

    # Introspection helpers: getattr, setattr, hasattr, dir.
    obj = Position("X", 1)
    show("hasattr", hasattr(obj, "qty"))
    show("getattr default", getattr(obj, "missing", "n/a"))
    setattr(obj, "qty", 99)
    show("setattr", obj.qty)

    # Context manager protocol on a class: __enter__ / __exit__.
    class Timer:
        def __enter__(self):
            self.start = time.perf_counter()
            return self

        def __exit__(self, exc_type, exc, tb):
            self.elapsed = time.perf_counter() - self.start
            return False     # False: do not swallow exceptions

    with Timer() as tm:
        sum(range(10_000))
    show("Timer elapsed > 0", tm.elapsed > 0)


# ============================================================================
# s12  EXCEPTIONS
# ============================================================================

def s12_exceptions():
    banner("s12  Exceptions")

    # try/except catches errors. Catch specific exceptions, not bare except.
    try:
        result = 10 / 0
    except ZeroDivisionError as err:
        show("caught", err)

    # Multiple except clauses; the first match wins.
    def parse(value):
        try:
            return int(value)
        except ValueError:
            return "bad value"
        except TypeError:
            return "bad type"

    show("parse('12')", parse("12"))
    show("parse('x')", parse("x"))
    show("parse(None)", parse(None))

    # Catch several exception types in one clause with a tuple.
    try:
        {}["missing"]
    except (KeyError, IndexError) as err:
        show("tuple catch", type(err).__name__)

    # else runs if NO exception occurred; finally ALWAYS runs.
    try:
        value = int("5")
    except ValueError:
        value = None
    else:
        show("else block", "no error")
    finally:
        show("finally block", "always runs")

    # raise your own errors.
    def withdraw(balance, amount):
        if amount > balance:
            raise ValueError(f"insufficient funds: {amount} > {balance}")
        return balance - amount

    try:
        withdraw(10, 50)
    except ValueError as err:
        show("raised", err)

    # Custom exception classes: subclass Exception.
    class DataError(Exception):
        """Base class for errors in this program."""

    class MissingColumnError(DataError):
        def __init__(self, column):
            super().__init__(f"missing column: {column}")
            self.column = column

    try:
        raise MissingColumnError("close")
    except DataError as err:
        show("custom", (type(err).__name__, err.column))

    # Exception chaining: "raise ... from ..." preserves the original cause.
    try:
        try:
            int("abc")
        except ValueError as inner:
            raise DataError("could not parse price") from inner
    except DataError as err:
        show("chained cause", type(err.__cause__).__name__)

    # Re-raise with a bare "raise" inside except.
    try:
        try:
            1 / 0
        except ZeroDivisionError:
            show("logging then re-raising", "...")
            raise
    except ZeroDivisionError:
        show("re-raised caught", True)

    # Common built-in exceptions to recognize.
    samples = [
        lambda: [1][5],            # IndexError
        lambda: {}["k"],           # KeyError
        lambda: int("x"),          # ValueError
        lambda: None.attr,         # AttributeError
        lambda: "a" + 1,           # TypeError
        lambda: undefined_name,    # NameError
        lambda: open("/no/such"),  # FileNotFoundError
        lambda: 1 / 0,             # ZeroDivisionError
        lambda: next(iter([])),    # StopIteration
    ]
    names = []
    for sample in samples:
        try:
            sample()
        except Exception as err:
            names.append(type(err).__name__)
    show("built-in errors", names)

    # Exception hierarchy: catching a parent catches children.
    show("KeyError is LookupError", issubclass(KeyError, LookupError))
    show("FileNotFoundError is OSError", issubclass(FileNotFoundError, OSError))

    # assert is for internal sanity checks, not user input validation.
    try:
        assert 1 + 1 == 3, "math is broken"
    except AssertionError as err:
        show("assert", err)

    # contextlib.suppress ignores specific exceptions concisely.
    with contextlib.suppress(FileNotFoundError):
        os.remove("/tmp/definitely_not_here.txt")
    show("suppress", "no error raised")

    # EAFP ("easier to ask forgiveness than permission") vs LBYL ("look before you leap").
    config = {"timeout": 5}
    try:
        timeout = config["retries"]
    except KeyError:
        timeout = 3
    show("EAFP", timeout)

    # traceback module formats the full error trace.
    import traceback
    try:
        1 / 0
    except ZeroDivisionError:
        text = traceback.format_exc()
        show("traceback lines", len(text.splitlines()))

    # ExceptionGroup and except* (Python 3.11+) for handling several errors at once.
    try:
        raise ExceptionGroup("multiple", [ValueError("a"), TypeError("b")])
    except* ValueError as eg:
        show("except* ValueError", [str(e) for e in eg.exceptions])
    except* TypeError as eg:
        show("except* TypeError", [str(e) for e in eg.exceptions])

    # Add notes to an exception (3.11+).
    try:
        try:
            int("x")
        except ValueError as err:
            err.add_note("while parsing row 17")
            raise
    except ValueError as err:
        show("notes", err.__notes__)

    # Warnings are non-fatal messages.
    import warnings
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        warnings.warn("this is deprecated", DeprecationWarning)
    show("warnings captured", len(caught))

    # Validate and convert user input safely.
    def to_float(text, default=None):
        try:
            return float(text.replace(",", ""))
        except (ValueError, AttributeError):
            return default

    show("to_float('1,234.5')", to_float("1,234.5"))
    show("to_float('n/a')", to_float("n/a", 0.0))


# ============================================================================
# s13  FILES: open, pathlib, csv, json
# ============================================================================

def s13_files():
    banner("s13  Files: open, pathlib, csv, json")

    # Use a temp directory so this demo never touches your real files.
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)

        # pathlib builds paths with the / operator (works on every OS).
        file_path = folder / "notes.txt"
        show("path name", file_path.name)
        show("stem / suffix", (file_path.stem, file_path.suffix))
        show("parent == folder", file_path.parent == folder)
        show("with_suffix", file_path.with_suffix(".md").name)

        # Write text. Mode "w" truncates; always give encoding explicitly.
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("line one\n")
            f.write("line two\n")
            f.writelines(["line three\n", "line four\n"])

        # Read the whole file as one string.
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
        show("read()", repr(content[:20]))

        # Read line by line (memory-friendly for huge files).
        with open(file_path, encoding="utf-8") as f:
            for number, line in enumerate(f, start=1):
                show(f"line {number}", line.rstrip("\n"))

        # readlines() returns a list; readline() returns one line.
        with open(file_path, encoding="utf-8") as f:
            first = f.readline()
            rest = f.readlines()
        show("readline / readlines", (first.strip(), len(rest)))

        # Append mode "a" adds to the end.
        with open(file_path, "a", encoding="utf-8") as f:
            f.write("line five\n")

        # pathlib shortcuts for small files.
        file_path.write_text("hello\nworld\n", encoding="utf-8")
        show("read_text", file_path.read_text(encoding="utf-8").split())

        # Binary files use "rb" / "wb" and work with bytes.
        bin_path = folder / "data.bin"
        bin_path.write_bytes(bytes([0, 1, 2, 255]))
        show("read_bytes", list(bin_path.read_bytes()))

        # Existence checks and file info.
        show("exists", file_path.exists())
        show("is_file / is_dir", (file_path.is_file(), folder.is_dir()))
        show("size bytes", file_path.stat().st_size)

        # Make directories and list contents.
        sub = folder / "reports" / "2024"
        sub.mkdir(parents=True, exist_ok=True)
        (sub / "q1.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (sub / "q2.csv").write_text("a,b\n3,4\n", encoding="utf-8")
        show("iterdir", sorted(p.name for p in folder.iterdir()))
        show("glob *.csv", sorted(p.name for p in folder.glob("**/*.csv")))
        show("rglob", len(list(folder.rglob("*"))))

        # Rename, copy, delete.
        import shutil
        renamed = file_path.rename(folder / "renamed.txt")
        shutil.copy(renamed, folder / "copy.txt")
        (folder / "copy.txt").unlink()
        show("after rename/copy/unlink", sorted(p.name for p in folder.iterdir()))

        # os.walk traverses a directory tree.
        for root, dirs, files in os.walk(folder):
            for name in files:
                if name.endswith(".csv"):
                    show("os.walk csv", name)

        # CSV: csv.reader gives lists; csv.DictReader gives dicts keyed by header.
        csv_path = folder / "prices.csv"
        rows = [
            {"date": "2024-01-02", "symbol": "AAPL", "close": "185.64"},
            {"date": "2024-01-03", "symbol": "AAPL", "close": "184.25"},
            {"date": "2024-01-04", "symbol": "AAPL", "close": "181.91"},
        ]
        # newline="" is required when writing CSV so Python does not double newlines.
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["date", "symbol", "close"])
            writer.writeheader()
            writer.writerows(rows)

        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            loaded = list(reader)
        show("DictReader rows", len(loaded))
        show("first row", loaded[0])

        with open(csv_path, newline="", encoding="utf-8") as f:
            plain = list(csv.reader(f))
        show("csv.reader header", plain[0])

        # CSV values are strings; convert types yourself.
        closes = [float(r["close"]) for r in loaded]
        show("closes as float", closes)

        # Other CSV dialects: tab-separated, custom quoting.
        tsv_path = folder / "data.tsv"
        with open(tsv_path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
            w.writerow(["name", "note"])
            w.writerow(["Ada", 'said "hi", then left'])
        show("tsv text", repr(tsv_path.read_text(encoding="utf-8")))

        # JSON: json.dump writes to a file; json.dumps returns a string.
        json_path = folder / "config.json"
        config = {"db": {"host": "localhost", "port": 3306}, "symbols": ["AAPL", "MSFT"]}
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
        with open(json_path, encoding="utf-8") as f:
            reloaded = json.load(f)
        show("json round trip equal", reloaded == config)
        show("json pretty", json.dumps(config, indent=2).splitlines()[:3])

        # JSON cannot encode Decimal/datetime directly; provide a default= hook.
        def encode_extra(obj):
            if isinstance(obj, Decimal):
                return str(obj)
            if isinstance(obj, (datetime, date)):
                return obj.isoformat()
            raise TypeError(f"cannot encode {type(obj)}")

        payload = {"price": Decimal("19.99"), "when": date(2024, 1, 2)}
        show("json default hook", json.dumps(payload, default=encode_extra))

        # parse_float=Decimal keeps exact decimals on load.
        exact = json.loads('{"price": 19.99}', parse_float=Decimal)
        show("parse_float=Decimal", exact)

        # JSON Lines: one JSON object per line, good for streaming big datasets.
        jl_path = folder / "events.jsonl"
        with open(jl_path, "w", encoding="utf-8") as f:
            for i in range(3):
                f.write(json.dumps({"id": i, "ok": i % 2 == 0}) + "\n")
        with open(jl_path, encoding="utf-8") as f:
            events = [json.loads(line) for line in f]
        show("jsonl", events)

        # pickle stores arbitrary Python objects. Only unpickle data you trust.
        import pickle
        pk_path = folder / "obj.pkl"
        with open(pk_path, "wb") as f:
            pickle.dump({"a": [1, 2, 3]}, f)
        with open(pk_path, "rb") as f:
            show("pickle load", pickle.load(f))

        # gzip transparently compresses text files.
        import gzip
        gz_path = folder / "big.txt.gz"
        with gzip.open(gz_path, "wt", encoding="utf-8") as f:
            f.write("compress me " * 100)
        with gzip.open(gz_path, "rt", encoding="utf-8") as f:
            show("gzip read", f.read()[:12])

        # zipfile reads/writes .zip archives.
        import zipfile
        zip_path = folder / "bundle.zip"
        with zipfile.ZipFile(zip_path, "w") as z:
            z.write(csv_path, arcname="prices.csv")
        with zipfile.ZipFile(zip_path) as z:
            show("zip contents", z.namelist())

        # Atomic write pattern: write to temp file then replace.
        target = folder / "important.json"
        tmp_file = target.with_suffix(".tmp")
        tmp_file.write_text(json.dumps({"ok": True}), encoding="utf-8")
        tmp_file.replace(target)
        show("atomic write", target.read_text(encoding="utf-8"))

    # Environment variables and paths.
    show("cwd is a Path", isinstance(Path.cwd(), Path))
    show("home exists", Path.home().exists())
    show("env var with default", os.environ.get("MY_UNSET_VAR", "default"))
    show("os.path.join", os.path.join("a", "b", "c.txt"))
    show("os.path.splitext", os.path.splitext("report.final.csv"))
    show("os.path.basename", os.path.basename("/x/y/z.txt"))

    # Standard in/out streams.
    sys.stdout.write("written via sys.stdout\n")
    print("to stderr", file=sys.stderr)


# ============================================================================
# s14  DATES AND TIMES
# ============================================================================

def s14_dates():
    banner("s14  Dates and times")

    # date, time, datetime, timedelta are the four core types.
    d = date(2024, 3, 15)
    t = dtime(14, 30, 5)
    dt = datetime(2024, 3, 15, 14, 30, 5)
    show("date", d)
    show("time", t)
    show("datetime", dt)

    # Current date/time. Prefer timezone-aware UTC datetimes for stored data.
    show("today() type", type(date.today()).__name__)
    show("now() type", type(datetime.now()).__name__)
    now_utc = datetime.now(timezone.utc)
    show("aware UTC tzinfo", now_utc.tzinfo)

    # Attributes.
    show("year/month/day", (dt.year, dt.month, dt.day))
    show("hour/minute/second", (dt.hour, dt.minute, dt.second))
    show("weekday() Mon=0", dt.weekday())
    show("isoweekday() Mon=1", dt.isoweekday())
    show("isocalendar", tuple(dt.isocalendar()))

    # timedelta: a duration. Arithmetic with dates/datetimes just works.
    week = timedelta(days=7)
    show("date + 7 days", d + week)
    show("date - date", date(2024, 12, 25) - d)
    show("days until", (date(2024, 12, 25) - d).days)
    show("timedelta math", timedelta(hours=36).total_seconds())
    show("timedelta parts", (timedelta(hours=36).days, timedelta(hours=36).seconds))

    # strftime: datetime -> string. strptime: string -> datetime.
    show("strftime", dt.strftime("%Y-%m-%d %H:%M:%S"))
    show("strftime pretty", dt.strftime("%A, %B %d, %Y"))
    show("strftime 12h", dt.strftime("%I:%M %p"))
    parsed = datetime.strptime("03/15/2024 09:45", "%m/%d/%Y %H:%M")
    show("strptime", parsed)

    # ISO 8601 is the safest format for storage and exchange.
    show("isoformat", dt.isoformat())
    show("fromisoformat", datetime.fromisoformat("2024-03-15T14:30:05"))
    show("date.fromisoformat", date.fromisoformat("2024-03-15"))

    # Format codes you will use all the time.
    codes = {
        "%Y": "4-digit year", "%y": "2-digit year", "%m": "month 01-12",
        "%B": "month name", "%b": "short month", "%d": "day 01-31",
        "%H": "hour 00-23", "%I": "hour 01-12", "%M": "minute",
        "%S": "second", "%A": "weekday name", "%a": "short weekday",
        "%j": "day of year", "%U": "week number", "%z": "UTC offset",
    }
    show("format codes", len(codes))

    # Replace parts or combine date and time.
    show("replace", dt.replace(hour=0, minute=0, second=0))
    show("combine", datetime.combine(d, t))
    show("date() / time()", (dt.date(), dt.time()))

    # Timezones with zoneinfo (standard library, Python 3.9+).
    try:
        from zoneinfo import ZoneInfo
        ny = datetime(2024, 3, 15, 9, 30, tzinfo=ZoneInfo("America/New_York"))
        utc = ny.astimezone(timezone.utc)
        show("NY market open in UTC", utc.isoformat())
        tokyo = ny.astimezone(ZoneInfo("Asia/Tokyo"))
        show("same moment in Tokyo", tokyo.isoformat())
    except Exception as err:
        show("zoneinfo unavailable", type(err).__name__)

    # Naive vs aware datetimes cannot be compared; make both aware.
    try:
        datetime(2024, 1, 1) < datetime(2024, 1, 1, tzinfo=timezone.utc)
    except TypeError:
        show("naive vs aware", "TypeError")

    # Unix timestamps: seconds since 1970-01-01 UTC.
    ts = datetime(2024, 1, 1, tzinfo=timezone.utc).timestamp()
    show("timestamp", ts)
    show("fromtimestamp UTC", datetime.fromtimestamp(ts, tz=timezone.utc))

    # time module: epoch seconds, sleeping, timing.
    show("time.time() > 0", time.time() > 0)
    start = time.perf_counter()
    time.sleep(0.01)
    show("perf_counter elapsed ~", f"{time.perf_counter() - start:.2f}s")

    # Generate a range of dates.
    start_day = date(2024, 1, 1)
    days = [start_day + timedelta(days=i) for i in range(5)]
    show("date range", [x.isoformat() for x in days])

    # Business days (weekdays only) in a range.
    bdays = [x for x in (start_day + timedelta(days=i) for i in range(14)) if x.weekday() < 5]
    show("weekdays in 14 days", len(bdays))

    # First/last day of month using calendar.
    import calendar
    show("monthrange(2024, 2)", calendar.monthrange(2024, 2))
    show("isleap(2024)", calendar.isleap(2024))
    show("month_name[3]", calendar.month_name[3])

    # Age / elapsed time in years.
    born = date(1990, 6, 15)
    today = date(2024, 3, 15)
    age = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
    show("age", age)

    # Sort and group datetimes: they compare naturally.
    stamps = [datetime(2024, 1, 3), datetime(2024, 1, 1), datetime(2024, 1, 2)]
    show("sorted dates", [s.day for s in sorted(stamps)])
    show("max date", max(stamps).day)

    # Truncate a datetime to the hour / day.
    show("floor to hour", dt.replace(minute=0, second=0, microsecond=0))
    show("floor to day", datetime.combine(dt.date(), dtime.min))

    # Parse several formats until one works.
    def parse_flexible(text):
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d %b %Y", "%B %d, %Y"):
            try:
                return datetime.strptime(text, fmt).date()
            except ValueError:
                continue
        return None

    for sample in ["2024-03-15", "03/15/2024", "15 Mar 2024", "March 15, 2024", "garbage"]:
        show(f"flexible {sample!r}", parse_flexible(sample))


# ============================================================================
# s15  REGULAR EXPRESSIONS
# ============================================================================

def s15_regex():
    banner("s15  Regular expressions")

    # Always use raw strings (r"...") for patterns.
    text = "Order #1234 shipped 2024-03-15 to ada@example.com for $1,299.50"

    # re.search finds the FIRST match anywhere; returns a Match or None.
    m = re.search(r"\d{4}-\d{2}-\d{2}", text)
    show("search", m.group() if m else None)
    show("span", m.span() if m else None)

    # re.match anchors at the START; re.fullmatch must match the WHOLE string.
    show("match at start", re.match(r"Order", text) is not None)
    show("fullmatch", re.fullmatch(r"\d+", "12345") is not None)

    # findall returns all matches as a list of strings (or tuples if groups).
    show("findall digits", re.findall(r"\d+", text))
    show("findall dollars", re.findall(r"\$[\d,]+\.\d{2}", text))

    # Groups capture parts of a match.
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
    show("groups", m.groups())
    show("group(1)", m.group(1))

    # Named groups are self-documenting.
    m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", text)
    show("groupdict", m.groupdict())

    # finditer yields Match objects (with positions) lazily.
    for match in re.finditer(r"#(\d+)", text):
        show("finditer", (match.group(1), match.start()))

    # sub replaces matches; the replacement can be a function.
    show("sub", re.sub(r"\d", "#", "a1b22c333"))
    show("sub with backrefs", re.sub(r"(\w+)@(\w+)", r"\2 at \1", "ada@example"))
    show("sub with function", re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "3 apples 10 pears"))
    show("subn count", re.subn(r"a", "A", "banana"))

    # split on a pattern.
    show("split", re.split(r"[,;\s]+", "a, b;c   d"))
    show("split keep delimiters", re.split(r"([,;])", "a,b;c"))

    # Compile a pattern once if you reuse it.
    price_re = re.compile(r"\$(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)")
    amounts = [float(x.replace(",", "")) for x in price_re.findall("Costs $1,299.50 or $45 or $3.10")]
    show("compiled amounts", amounts)

    # Flags: IGNORECASE, MULTILINE, DOTALL, VERBOSE.
    show("IGNORECASE", re.findall(r"python", "Python PYTHON python", re.IGNORECASE))
    multi = "first\nsecond\nthird"
    show("MULTILINE ^", re.findall(r"^\w+", multi, re.MULTILINE))
    show("DOTALL", re.search(r"first.*third", multi, re.DOTALL) is not None)

    # VERBOSE lets you add whitespace and comments inside a pattern.
    phone_re = re.compile(r"""
        \(?(\d{3})\)?   # area code, optional parentheses
        [-.\s]?         # separator
        (\d{3})         # prefix
        [-.\s]?         # separator
        (\d{4})         # line number
    """, re.VERBOSE)
    show("phone", phone_re.search("call (555) 123-4567 now").groups())

    # Greedy vs lazy quantifiers.
    html = "<b>bold</b> and <i>italic</i>"
    show("greedy", re.findall(r"<.+>", html))
    show("lazy", re.findall(r"<.+?>", html))

    # Lookahead / lookbehind match context without consuming it.
    show("lookbehind $", re.findall(r"(?<=\$)\d+", "cost $50 and 70"))
    show("lookahead", re.findall(r"\w+(?=@)", "ada@x.com bob@y.org"))
    show("negative lookahead", re.findall(r"\b(?!the\b)\w{3}\b", "the cat and the dog"))

    # Alternation and anchors.
    show("alternation", re.findall(r"cat|dog", "cat dog bird"))
    show("word boundary", re.findall(r"\bcat\b", "cat concatenate cat."))

    # Common character classes: \d digit, \w word, \s space, . any char.
    show("\\w+ words", re.findall(r"\w+", "hello, world! 42"))

    # Escape user text before putting it into a pattern.
    literal = "a+b (c)"
    show("re.escape", re.escape(literal))
    show("escaped search", re.search(re.escape(literal), "x a+b (c) y") is not None)

    # Practical: extract tickers like $AAPL from text.
    tweet = "Buying $AAPL and $MSFT today, avoiding $TSLA. Price is $5 not a ticker."
    show("tickers", re.findall(r"\$([A-Z]{1,5})\b", tweet))

    # Practical: parse a log line.
    log = '127.0.0.1 - - [15/Mar/2024:10:20:30 +0000] "GET /index.html HTTP/1.1" 200 5123'
    log_re = re.compile(
        r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) [^"]*" '
        r'(?P<status>\d{3}) (?P<size>\d+)'
    )
    show("log parse", log_re.match(log).groupdict())

    # Practical: clean whitespace and normalise text.
    messy = "  too    many\t\tspaces \n here "
    show("normalize whitespace", re.sub(r"\s+", " ", messy).strip())

    # Practical: validate simple formats (this email regex is intentionally basic).
    email_re = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
    for candidate in ["ada@example.com", "not-an-email", "a@b.co"]:
        show(f"email {candidate}", bool(email_re.match(candidate)))

    # Practical: parse numbers with currency symbols and parentheses for negatives.
    def parse_money(text):
        negative = text.strip().startswith("(") or "-" in text
        digits = re.sub(r"[^\d.]", "", text)
        value = Decimal(digits or "0")
        return -value if negative else value

    show("(1,234.50)", parse_money("(1,234.50)"))
    show("$99.99", parse_money("$99.99"))


# ============================================================================
# s16  ITERTOOLS, FUNCTOOLS, OPERATOR
# ============================================================================

def s16_itertools():
    banner("s16  itertools, functools, operator")

    # itertools.count / cycle / repeat are infinite iterators.
    show("count", list(itertools.islice(itertools.count(10, 5), 4)))
    show("cycle", list(itertools.islice(itertools.cycle("ab"), 5)))
    show("repeat", list(itertools.repeat("x", 3)))

    # chain joins iterables; chain.from_iterable flattens one level.
    show("chain", list(itertools.chain([1, 2], (3,), "ab")))

    # islice slices any iterator: islice(it, stop) or (start, stop, step).
    show("islice", list(itertools.islice(range(100), 10, 20, 3)))

    # accumulate gives running totals (or any running function).
    show("accumulate sum", list(itertools.accumulate([1, 2, 3, 4])))
    show("accumulate max", list(itertools.accumulate([3, 1, 4, 1, 5], max)))
    show("accumulate product", list(itertools.accumulate([1, 2, 3, 4], operator.mul)))

    # groupby groups CONSECUTIVE items; sort by the same key first.
    data = [("fruit", "apple"), ("veg", "kale"), ("fruit", "fig"), ("veg", "leek")]
    data.sort(key=lambda t: t[0])
    for key, group in itertools.groupby(data, key=lambda t: t[0]):
        show(f"groupby {key}", [item for _, item in group])

    # Combinatorics.
    show("product", list(itertools.product("ab", [1, 2])))
    show("permutations", list(itertools.permutations([1, 2, 3], 2)))
    show("combinations", list(itertools.combinations("abcd", 2)))
    show("combinations_with_replacement", list(itertools.combinations_with_replacement("ab", 2)))

    # product(repeat=n) is a flat nested loop.
    show("product repeat", len(list(itertools.product([0, 1], repeat=3))))

    # takewhile / dropwhile / filterfalse / compress.
    show("takewhile", list(itertools.takewhile(lambda n: n < 4, [1, 2, 3, 4, 1])))
    show("dropwhile", list(itertools.dropwhile(lambda n: n < 4, [1, 2, 3, 4, 1])))
    show("filterfalse", list(itertools.filterfalse(lambda n: n % 2, range(8))))
    show("compress", list(itertools.compress("abcdef", [1, 0, 1, 0, 1, 0])))

    # starmap applies a function to argument tuples.
    show("starmap", list(itertools.starmap(pow, [(2, 3), (3, 2)])))

    # tee splits one iterator into several independent ones.
    a, b = itertools.tee(range(3))
    show("tee", (list(a), list(b)))

    # pairwise yields overlapping pairs (3.10+); batched exists in 3.12+.
    show("pairwise", list(itertools.pairwise([1, 4, 9, 16])))
    prices = [100, 102, 101, 105]
    show("daily changes", [b - a for a, b in itertools.pairwise(prices)])

    # functools.reduce, partial, lru_cache, cache, cached_property, total_ordering.
    show("reduce sum", functools.reduce(lambda acc, x: acc + x, [1, 2, 3], 10))

    @functools.total_ordering
    class Grade:
        def __init__(self, score):
            self.score = score

        def __eq__(self, other):
            return self.score == other.score

        def __lt__(self, other):
            return self.score < other.score

    show("total_ordering >=", Grade(90) >= Grade(80))

    class Report:
        @functools.cached_property
        def expensive(self):
            show("computing once", "...")
            return 42

    r = Report()
    r.expensive
    show("cached_property", r.expensive)

    @functools.singledispatch
    def render(value):
        return f"object {value!r}"

    @render.register
    def _(value: int):
        return f"int {value}"

    @render.register
    def _(value: list):
        return f"list of {len(value)}"

    show("singledispatch", (render(1), render([1, 2]), render("x")))

    # operator module: function versions of operators (great for key=).
    pairs = [("b", 2), ("a", 3), ("c", 1)]
    show("itemgetter sort", sorted(pairs, key=operator.itemgetter(1)))
    show("itemgetter multi", operator.itemgetter(0, 1)(("x", "y", "z")))
    Point = namedtuple("Point", "x y")
    show("attrgetter", sorted([Point(3, 1), Point(1, 2)], key=operator.attrgetter("x")))
    show("methodcaller", operator.methodcaller("upper")("abc"))
    show("operator.add", operator.add(2, 3))
    show("operator.contains", operator.contains([1, 2], 2))

    # Practical: running statistics with accumulate.
    returns = [0.01, -0.02, 0.015, 0.03]
    growth = list(itertools.accumulate(returns, lambda acc, r: acc * (1 + r), initial=1.0))
    show("growth of $1", [round(g, 4) for g in growth])


# ============================================================================
# s17  CONTEXT MANAGERS, ITERATORS, TYPING
# ============================================================================

def s17_context_iter_typing():
    banner("s17  Context managers, iterators, typing")

    # The with statement guarantees cleanup (closing files, releasing locks).
    with open(__file__, encoding="utf-8") as f:
        first_line = f.readline().strip()
    show("file closed after with", f.closed)
    show("first line of this file", first_line)

    # contextlib.contextmanager turns a generator into a context manager.
    @contextlib.contextmanager
    def timer(label):
        start = time.perf_counter()
        try:
            yield
        finally:
            show(f"timer {label}", f"{(time.perf_counter() - start) * 1000:.2f} ms")

    with timer("sum"):
        sum(range(50_000))

    # Yield a value to bind with "as".
    @contextlib.contextmanager
    def temp_setting(settings, key, value):
        old = settings.get(key)
        settings[key] = value
        try:
            yield settings
        finally:
            settings[key] = old

    cfg = {"mode": "prod"}
    with temp_setting(cfg, "mode", "test") as s:
        show("inside with", s["mode"])
    show("after with", cfg["mode"])

    # Several context managers in one statement.
    with tempfile.TemporaryDirectory() as tmp, open(Path(tmp) / "a.txt", "w") as f:
        f.write("x")
        show("two managers", Path(f.name).name)

    # contextlib.ExitStack manages a dynamic number of context managers.
    with ExitStack_demo() as stack_result:
        show("ExitStack opened", stack_result)

    # contextlib.redirect_stdout captures print output.
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        print("captured text")
    show("redirect_stdout", buffer.getvalue().strip())

    # Iterators: an object with __iter__ and __next__.
    class Countdown:
        def __init__(self, start):
            self.current = start

        def __iter__(self):
            return self

        def __next__(self):
            if self.current <= 0:
                raise StopIteration
            self.current -= 1
            return self.current + 1

    show("custom iterator", list(Countdown(4)))

    # iter() and next() are the manual interface to for loops.
    it = iter([10, 20])
    show("next, next", (next(it), next(it)))
    show("next with default", next(it, "done"))

    # iter(callable, sentinel) calls the callable until it returns the sentinel.
    reader = io.StringIO("abcdefgh")
    show("iter(callable, sentinel)", list(iter(lambda: reader.read(3), "")))

    # An iterable (has __iter__) vs an iterator (has __next__ too).
    show("list is iterable", hasattr([], "__iter__"))
    show("list is not an iterator", hasattr([], "__next__"))

    # Type hints: built-in generics (3.9+) and the | union syntax (3.10+).
    def avg(values: list[float]) -> float:
        return sum(values) / len(values)

    def lookup(table: dict[str, int], key: str) -> int | None:
        return table.get(key)

    show("avg", avg([1.0, 2.0, 4.5]))
    show("lookup", lookup({"a": 1}, "b"))

    # typing helpers: Callable, Iterable, TypeVar, Protocol, TypedDict, Literal.
    T = typing.TypeVar("T")

    def first(items: Iterable[T]) -> T:
        return next(iter(items))

    show("TypeVar first", first("xyz"))

    class Row(typing.TypedDict):
        symbol: str
        close: float

    row: Row = {"symbol": "AAPL", "close": 190.1}
    show("TypedDict", row)

    Side = typing.Literal["buy", "sell"]

    def place(side: Side, qty: int) -> str:
        return f"{side} {qty}"

    show("Literal", place("buy", 5))

    class SupportsClose(typing.Protocol):
        def close(self) -> None: ...

    show("Protocol defined", SupportsClose.__name__)

    # Type hints are metadata; read them with __annotations__ / get_type_hints.
    show("annotations", place.__annotations__)

    # Callable type hint.
    def apply_twice(func: Callable[[int], int], x: int) -> int:
        return func(func(x))

    show("Callable", apply_twice(lambda n: n + 3, 10))

    # Optional chaining by hand: guard against None.
    maybe = None
    show("None-safe", (maybe or {}).get("key", "fallback"))

    # sys and platform introspection.
    import platform
    show("python version", platform.python_version())
    show("sys.argv type", type(sys.argv).__name__)
    show("sys.platform", sys.platform)
    show("sys.path[0] is str", isinstance(sys.path[0], str))

    # Garbage collection and reference counts (rarely needed).
    import gc
    show("gc enabled", gc.isenabled())
    show("refcount of list", sys.getrefcount([]))

    # weakref allows referencing an object without keeping it alive.
    import weakref

    class Node:
        pass

    n = Node()
    ref = weakref.ref(n)
    show("weakref alive", ref() is n)

    # slots / sizeof for memory-aware work.
    show("sizeof int/str/list", (sys.getsizeof(1), sys.getsizeof("abc"), sys.getsizeof([])))

    # Dunder variables.
    show("__name__", __name__)
    show("__file__ is str", isinstance(__file__, str))


@contextlib.contextmanager
def ExitStack_demo():
    # ExitStack lets you register cleanups programmatically.
    with contextlib.ExitStack() as stack:
        files = [stack.enter_context(tempfile.TemporaryFile()) for _ in range(3)]
        yield f"{len(files)} temp files open"


# ============================================================================
# s18  CONCURRENCY
# ============================================================================

def s18_concurrency():
    banner("s18  Concurrency: threads, processes, asyncio")

    # Rule of thumb:
    #   I/O-bound (network, disk, database)  -> threads or asyncio
    #   CPU-bound (number crunching)         -> processes (the GIL blocks threads)

    # A function that simulates slow I/O.
    def fake_download(item_id):
        time.sleep(0.05)
        return f"data-{item_id}"

    # Sequential baseline.
    start = time.perf_counter()
    sequential = [fake_download(i) for i in range(6)]
    seq_time = time.perf_counter() - start

    # ThreadPoolExecutor runs I/O tasks in parallel with minimal code.
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=6) as pool:
        threaded = list(pool.map(fake_download, range(6)))
    thr_time = time.perf_counter() - start
    show("results equal", sequential == threaded)
    show("sequential vs threaded (s)", (round(seq_time, 2), round(thr_time, 2)))

    # submit() returns a Future; as_completed yields them as they finish.
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(fake_download, i): i for i in range(3)}
        done = []
        for fut in as_completed(futures):
            done.append((futures[fut], fut.result()))
    show("as_completed", sorted(done))

    # Exceptions inside tasks surface when you call .result().
    def boom():
        raise RuntimeError("task failed")

    with ThreadPoolExecutor(max_workers=1) as pool:
        fut = pool.submit(boom)
        try:
            fut.result()
        except RuntimeError as err:
            show("future error", err)

    # Raw threads and a Lock to protect shared state.
    counter = {"n": 0}
    lock = threading.Lock()

    def bump():
        for _ in range(1000):
            with lock:
                counter["n"] += 1

    threads = [threading.Thread(target=bump) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    show("locked counter (4000)", counter["n"])

    # queue.Queue is a thread-safe producer/consumer channel.
    import queue
    q = queue.Queue()
    results = []

    def worker():
        while True:
            item = q.get()
            if item is None:
                break
            results.append(item * 2)
            q.task_done()

    t = threading.Thread(target=worker)
    t.start()
    for i in range(5):
        q.put(i)
    q.put(None)
    t.join()
    show("queue worker", results)

    # threading.Event for signalling; Semaphore to limit concurrency (rate limiting).
    stop = threading.Event()
    show("event is_set", stop.is_set())
    stop.set()
    show("event after set", stop.is_set())

    sem = threading.Semaphore(2)

    def limited(i):
        with sem:
            time.sleep(0.01)
            return i

    with ThreadPoolExecutor(max_workers=5) as pool:
        show("semaphore limited", list(pool.map(limited, range(5))))

    # ProcessPoolExecutor for CPU-heavy work. Needs importable top-level functions,
    # so it is defined at module level (cpu_heavy below) and guarded by __main__.
    if __name__ == "__main__":
        with ProcessPoolExecutor(max_workers=2) as pool:
            show("process pool", list(pool.map(cpu_heavy, [10_000, 20_000])))

    # asyncio: single-threaded cooperative concurrency (great for many HTTP calls).
    async def fetch(i):
        await asyncio.sleep(0.05)     # replace with an async HTTP call (aiohttp/httpx)
        return f"async-{i}"

    async def run_all():
        # gather runs coroutines concurrently and keeps result order.
        return await asyncio.gather(*(fetch(i) for i in range(6)))

    start = time.perf_counter()
    async_results = asyncio.run(run_all())
    show("asyncio gather", async_results[:3])
    show("asyncio elapsed (s)", round(time.perf_counter() - start, 2))

    # Limit concurrency in asyncio with a Semaphore.
    async def limited_fetch(sem, i):
        async with sem:
            await asyncio.sleep(0.01)
            return i

    async def run_limited():
        sem = asyncio.Semaphore(3)
        return await asyncio.gather(*(limited_fetch(sem, i) for i in range(8)))

    show("asyncio semaphore", asyncio.run(run_limited()))

    # Timeouts and cancellation.
    async def slow():
        await asyncio.sleep(1)

    async def with_timeout():
        try:
            await asyncio.wait_for(slow(), timeout=0.02)
        except asyncio.TimeoutError:
            return "timed out"

    show("asyncio timeout", asyncio.run(with_timeout()))

    # asyncio.TaskGroup (3.11+) cancels siblings on failure.
    async def with_taskgroup():
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(fetch(i)) for i in range(3)]
        return [t.result() for t in tasks]

    show("TaskGroup", asyncio.run(with_taskgroup()))

    # asyncio.to_thread runs blocking code without blocking the event loop.
    async def blocking_in_thread():
        return await asyncio.to_thread(fake_download, 99)

    show("to_thread", asyncio.run(blocking_in_thread()))

    # Simple rate limiter: at most N calls per second.
    class RateLimiter:
        def __init__(self, per_second):
            self.min_interval = 1.0 / per_second
            self.last = 0.0

        def wait(self):
            elapsed = time.monotonic() - self.last
            if elapsed < self.min_interval:
                time.sleep(self.min_interval - elapsed)
            self.last = time.monotonic()

    limiter = RateLimiter(per_second=50)
    start = time.monotonic()
    for _ in range(5):
        limiter.wait()
    show("rate limited 5 calls (s)", round(time.monotonic() - start, 2))


# Top-level function so multiprocessing can pickle it.
def cpu_heavy(n):
    return sum(i * i for i in range(n))


# ============================================================================
# s19  LOGGING, ARGPARSE, TESTING, DEBUGGING
# ============================================================================

def s19_tooling():
    banner("s19  Logging, argparse, testing, debugging")

    # logging beats print() for anything beyond a quick script.
    logger = logging.getLogger("cheatsheet")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    # A handler decides WHERE logs go; a formatter decides HOW they look.
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s | %(name)s | %(message)s"))
    logger.addHandler(handler)

    # Levels, from least to most severe: DEBUG, INFO, WARNING, ERROR, CRITICAL.
    logger.debug("debug detail")
    logger.info("loaded %d rows", 250)          # use %s-style args, not f-strings
    logger.warning("slow response: %.2fs", 3.5)
    logger.error("query failed")
    show("log output", stream.getvalue().splitlines())

    # logger.exception logs the message plus the current traceback (use in except).
    try:
        1 / 0
    except ZeroDivisionError:
        logger.exception("math failed")
    show("exception logged", "Traceback" in stream.getvalue())

    # Typical real-world setup (not executed here to avoid changing global state):
    #   logging.basicConfig(
    #       level=logging.INFO,
    #       format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    #       handlers=[logging.FileHandler("app.log"), logging.StreamHandler()],
    #   )
    # Rotating logs:  logging.handlers.RotatingFileHandler("app.log", maxBytes=1_000_000, backupCount=3)

    # argparse builds command-line interfaces. Parse a fixed list here for the demo.
    parser = argparse.ArgumentParser(description="Download prices")
    parser.add_argument("symbol", help="ticker symbol")
    parser.add_argument("--days", type=int, default=30, help="history length")
    parser.add_argument("--verbose", "-v", action="store_true")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--tags", nargs="*", default=[])
    args = parser.parse_args(["AAPL", "--days", "90", "-v", "--tags", "a", "b"])
    show("argparse", vars(args))

    # Subcommands, e.g.  tool fetch ...   tool report ...
    top = argparse.ArgumentParser()
    sub = top.add_subparsers(dest="command", required=True)
    fetch_p = sub.add_parser("fetch")
    fetch_p.add_argument("url")
    sub.add_parser("report")
    show("subcommand", top.parse_args(["fetch", "http://x"]).command)

    # unittest: built-in testing framework. Run a tiny test case in-process.
    class TestMath(unittest.TestCase):
        def setUp(self):
            self.data = [1, 2, 3]

        def test_sum(self):
            self.assertEqual(sum(self.data), 6)

        def test_raises(self):
            with self.assertRaises(ZeroDivisionError):
                1 / 0

        def test_float(self):
            self.assertAlmostEqual(0.1 + 0.2, 0.3, places=7)

        def test_membership(self):
            self.assertIn(2, self.data)
            self.assertTrue(all(x > 0 for x in self.data))

    suite = unittest.TestLoader().loadTestsFromTestCase(TestMath)
    result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    show("unittest ran / failures", (result.testsRun, len(result.failures)))

    # pytest (pip install pytest) is the popular alternative: plain asserts.
    #   def test_sum():
    #       assert sum([1, 2, 3]) == 6
    #   @pytest.mark.parametrize("a,b,expected", [(1, 2, 3), (2, 2, 4)])
    #   def test_add(a, b, expected):
    #       assert a + b == expected
    # Run with:  pytest -q

    # unittest.mock replaces real objects (network, DB) in tests.
    from unittest import mock
    fake_response = mock.Mock()
    fake_response.json.return_value = {"price": 123.4}
    fake_response.status_code = 200
    show("mock.json()", fake_response.json())
    fake_response.json.assert_called_once()

    # mock.patch temporarily swaps a name.
    with mock.patch("time.time", return_value=1234.0):
        show("patched time.time", time.time())

    # doctest: examples inside docstrings double as tests.
    def add(a, b):
        """
        >>> add(2, 3)
        5
        """
        return a + b
    import doctest
    show("doctest", doctest.run_docstring_examples.__name__)

    # Debugging tools.
    #   breakpoint()          drop into the debugger (pdb) at this line
    #   python -m pdb x.py    run under the debugger
    #   python -X dev x.py    extra runtime checks
    #   python -m trace / cProfile for profiling

    # cProfile + pstats profile where time is spent.
    import cProfile
    import pstats
    profiler = cProfile.Profile()
    profiler.enable()
    sum(i * i for i in range(20_000))
    profiler.disable()
    out = io.StringIO()
    pstats.Stats(profiler, stream=out).sort_stats("cumulative").print_stats(3)
    show("profile output lines", len(out.getvalue().splitlines()) > 3)

    # timeit measures small snippets accurately.
    import timeit
    t_list = timeit.timeit("[i*i for i in range(100)]", number=2000)
    t_gen = timeit.timeit("sum(i*i for i in range(100))", number=2000)
    show("timeit list vs gen sum", (round(t_list, 4), round(t_gen, 4)))

    # tracemalloc tracks memory allocations.
    import tracemalloc
    tracemalloc.start()
    blob = [bytes(1000) for _ in range(100)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    show("tracemalloc KB", round(current / 1024))

    # Debug printing helpers.
    import pprint
    pprint.pprint({"nested": {"a": [1, 2, 3], "b": {"c": 4}}}, width=40)
    show("repr vs str", (repr("a\nb"), str("a\nb")))

    # inspect shows signatures and source.
    import inspect
    show("signature", inspect.signature(add))

    # A tiny script template: main() guard so imports do not run the program.
    #   def main(argv=None): ...
    #   if __name__ == "__main__":
    #       sys.exit(main())
    show("environment keys sample", sorted(os.environ)[:2] != [])

    # Configuration from environment variables with typed defaults.
    def env_int(name, default):
        try:
            return int(os.environ[name])
        except (KeyError, ValueError):
            return default

    show("env_int", env_int("NOT_SET_ANYWHERE", 8080))

    # Secrets belong in environment variables or a secrets manager, not in code.
    db_password = os.environ.get("DB_PASSWORD", "")
    show("secret loaded from env", bool(db_password) or "not set")

    # secrets module generates cryptographically strong random values.
    import secrets
    show("secrets.token_hex length", len(secrets.token_hex(16)))


# ============================================================================
# s20  requests.Session FOR DATA MINING
# ============================================================================

# To keep this section runnable offline, we start a tiny HTTP server on
# localhost that mimics a paginated JSON API with cookies and headers.
# Everything the Session code below does works the same against a real site.

import http.server
import socketserver
from urllib.parse import urlparse, parse_qs


class DemoHandler(http.server.BaseHTTPRequestHandler):
    # Fake dataset: 25 "price rows" served 10 per page.
    DATA = [{"id": i, "symbol": "AAPL", "close": 180 + i * 0.5} for i in range(1, 26)]

    def log_message(self, *args):          # silence default request logging
        pass

    def _send_json(self, payload, status=200, extra_headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        qs = parse_qs(url.query)
        if url.path == "/login":
            # Sets a session cookie the client should send back automatically.
            self._send_json({"ok": True}, extra_headers={"Set-Cookie": "sid=abc123; Path=/"})
        elif url.path == "/prices":
            if "sid=abc123" not in (self.headers.get("Cookie") or ""):
                self._send_json({"error": "login required"}, status=401)
                return
            page = int(qs.get("page", ["1"])[0])
            size = 10
            chunk = self.DATA[(page - 1) * size: page * size]
            self._send_json({
                "page": page,
                "results": chunk,
                "next": page + 1 if page * size < len(self.DATA) else None,
            })
        elif url.path == "/echo":
            self._send_json({"headers": dict(self.headers), "query": qs})
        elif url.path == "/flaky":
            DemoHandler.flaky_calls = getattr(DemoHandler, "flaky_calls", 0) + 1
            if DemoHandler.flaky_calls < 3:
                self._send_json({"error": "try later"}, status=503, extra_headers={"Retry-After": "0"})
            else:
                self._send_json({"ok": True, "after_calls": DemoHandler.flaky_calls})
        elif url.path == "/page":
            html = b"""<html><body>
              <h1>Quotes</h1>
              <table id="q"><tr><th>Symbol</th><th>Price</th></tr>
              <tr><td>AAPL</td><td>190.10</td></tr>
              <tr><td>MSFT</td><td>410.25</td></tr></table>
              <a href="/prices?page=1" class="nav">prices</a>
            </body></html>"""
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
        else:
            self._send_json({"error": "not found"}, status=404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        self._send_json({"received": body, "content_type": self.headers.get("Content-Type")})


@contextlib.contextmanager
def demo_server():
    # Port 0 asks the OS for any free port.
    server = socketserver.TCPServer(("127.0.0.1", 0), DemoHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


def s20_requests_session():
    banner("s20  requests.Session for data mining")
    if not HAVE_REQUESTS:
        print("requests is not installed (pip install requests); showing code only.")
        return

    with demo_server() as base:
        # One-off request: requests.get opens a new connection every time.
        r = requests.get(f"{base}/echo", params={"q": "aapl", "n": 5}, timeout=5)
        show("status_code", r.status_code)
        show("url with params", r.url.split("/")[-1])
        show("json()", r.json()["query"])

        # A Session reuses the TCP connection (faster) and persists cookies,
        # headers, and auth across requests. Use it for anything with >1 request.
        session = requests.Session()

        # Headers set on the session are sent with every request.
        session.headers.update({
            "User-Agent": "my-research-bot/1.0 (contact: you@example.com)",
            "Accept": "application/json",
        })
        r = session.get(f"{base}/echo", timeout=5)
        show("UA sent", r.json()["headers"].get("User-Agent"))

        # Before logging in, a protected endpoint refuses us.
        r = session.get(f"{base}/prices", timeout=5)
        show("before login", r.status_code)

        # Logging in sets a cookie; the Session stores and resends it automatically.
        session.get(f"{base}/login", timeout=5)
        show("cookies", session.cookies.get_dict())
        r = session.get(f"{base}/prices", params={"page": 1}, timeout=5)
        show("after login", r.status_code)

        # Response anatomy.
        show("ok / reason", (r.ok, r.reason))
        show("content-type", r.headers["Content-Type"])
        show("text[:30]", r.text[:30])
        show("len(content) bytes", len(r.content))
        show("elapsed", r.elapsed.total_seconds() < 5)
        show("encoding", r.encoding)

        # raise_for_status() turns 4xx/5xx into exceptions.
        bad = session.get(f"{base}/missing", timeout=5)
        try:
            bad.raise_for_status()
        except requests.HTTPError as err:
            show("raise_for_status", err.response.status_code)

        # POST: json= sends JSON; data= sends form-encoded data.
        r = session.post(f"{base}/echo", json={"symbol": "AAPL"}, timeout=5)
        show("POST json", (r.json()["content_type"], r.json()["received"]))
        r = session.post(f"{base}/echo", data={"symbol": "MSFT"}, timeout=5)
        show("POST form", r.json()["received"])

        # Pagination: loop until the API says there are no more pages.
        def fetch_all(session, base_url):
            page, rows = 1, []
            while page:
                resp = session.get(f"{base_url}/prices", params={"page": page}, timeout=5)
                resp.raise_for_status()
                payload = resp.json()
                rows.extend(payload["results"])
                page = payload["next"]
                time.sleep(0.01)             # be polite: pause between requests
            return rows

        rows = fetch_all(session, base)
        show("paginated rows", len(rows))

        # Set a default timeout for every request by wrapping send/request.
        class TimeoutSession(requests.Session):
            def __init__(self, timeout=10):
                super().__init__()
                self.default_timeout = timeout

            def request(self, method, url, **kwargs):
                kwargs.setdefault("timeout", self.default_timeout)
                return super().request(method, url, **kwargs)

        ts = TimeoutSession(timeout=3)
        show("TimeoutSession ok", ts.get(f"{base}/echo").ok)

        # Automatic retries with exponential backoff via urllib3's Retry.
        from requests.adapters import HTTPAdapter
        from urllib3.util.retry import Retry

        retry = Retry(
            total=5,
            backoff_factor=0.05,                       # sleep 0.05, 0.1, 0.2 ...
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET", "HEAD"],           # only retry idempotent calls
            respect_retry_after_header=True,
        )
        adapter = HTTPAdapter(max_retries=retry, pool_connections=10, pool_maxsize=10)
        robust = requests.Session()
        robust.mount("http://", adapter)
        robust.mount("https://", adapter)
        r = robust.get(f"{base}/flaky", timeout=5)
        show("retry succeeded", r.json())

        # Streaming large downloads in chunks avoids loading all into memory.
        with robust.get(f"{base}/prices?page=1", stream=True, timeout=5) as resp:
            total_bytes = sum(len(chunk) for chunk in resp.iter_content(chunk_size=64))
        show("streamed bytes", total_bytes > 0)

        # Handle common network errors.
        try:
            requests.get("http://127.0.0.1:9/", timeout=0.5)   # nothing listens on port 9
        except requests.ConnectionError:
            show("ConnectionError", "caught")
        except requests.Timeout:
            show("Timeout", "caught")

        # Authentication options (examples; not executed):
        #   session.auth = ("user", "password")              # HTTP Basic
        #   session.headers["Authorization"] = f"Bearer {token}"
        #   session.params = {"apikey": os.environ["API_KEY"]}   # sent with every request

        # Other useful options (not executed):
        #   session.proxies = {"https": "http://proxy:8080"}
        #   session.verify = True                  # keep TLS verification ON
        #   r = session.get(url, allow_redirects=False)
        #   r.history                              # list of redirect responses

        # Always close sessions when finished (or use "with").
        session.close()
        with requests.Session() as s2:
            show("session as context manager", s2.get(f"{base}/echo", timeout=5).ok)

        # Cache responses on disk so repeated runs do not hammer the server.
        cache_dir = Path(tempfile.mkdtemp())

        def cached_get(session, url, ttl=3600):
            key = cache_dir / (re.sub(r"\W+", "_", url) + ".json")
            if key.exists() and time.time() - key.stat().st_mtime < ttl:
                return json.loads(key.read_text(encoding="utf-8"))
            resp = session.get(url, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            key.write_text(json.dumps(data), encoding="utf-8")
            return data

        with requests.Session() as s3:
            s3.get(f"{base}/login", timeout=5)
            first = cached_get(s3, f"{base}/prices?page=2")
            second = cached_get(s3, f"{base}/prices?page=2")   # served from disk
        show("cached equal", first == second)

        # Concurrent downloads: one Session per thread is the safest pattern.
        local = threading.local()

        def thread_session():
            if not hasattr(local, "session"):
                local.session = requests.Session()
                local.session.get(f"{base}/login", timeout=5)
            return local.session

        def get_page(page):
            return thread_session().get(f"{base}/prices", params={"page": page}, timeout=5).json()

        with ThreadPoolExecutor(max_workers=3) as pool:
            pages = list(pool.map(get_page, [1, 2, 3]))
        show("parallel pages", [len(p["results"]) for p in pages])

    # Mining etiquette (not security, just good practice): check robots.txt and the
    # site's terms, identify your bot in User-Agent, rate-limit, cache, and prefer
    # official APIs over scraping HTML whenever they exist.
    from urllib import robotparser
    rp = robotparser.RobotFileParser()
    rp.parse(["User-agent: *", "Disallow: /private"])
    show("robots can_fetch /public", rp.can_fetch("my-bot", "https://x.com/public"))
    show("robots can_fetch /private", rp.can_fetch("my-bot", "https://x.com/private"))

    # urllib.parse helps build and take apart URLs safely.
    from urllib.parse import urlencode, urljoin, quote
    show("urlencode", urlencode({"q": "a b", "n": 1}))
    show("urljoin", urljoin("https://x.com/a/b", "../c"))
    show("quote", quote("a b/c?"))
    show("urlparse", urlparse("https://x.com:8080/p?a=1#frag"))


# ============================================================================
# s21  HTML PARSING AND SCRAPING PATTERNS
# ============================================================================

def s21_scraping():
    banner("s21  HTML parsing and scraping patterns")

    html = """
    <html><head><title>Quotes</title></head><body>
      <h1 id="title">Market Quotes</h1>
      <table id="q">
        <tr><th>Symbol</th><th>Price</th><th>Change</th></tr>
        <tr class="row"><td>AAPL</td><td>190.10</td><td>+1.2%</td></tr>
        <tr class="row"><td>MSFT</td><td>410.25</td><td>-0.4%</td></tr>
        <tr class="row"><td>TSLA</td><td>250.00</td><td>+3.1%</td></tr>
      </table>
      <ul><li><a href="/a">A</a></li><li><a href="https://other.com/b">B</a></li></ul>
    </body></html>
    """

    if HAVE_BS4:
        # BeautifulSoup parses HTML into a tree you can search.
        # "html.parser" is built in; "lxml" is faster if installed.
        soup = BeautifulSoup(html, "html.parser")

        # Find by tag, id, class.
        show("title text", soup.title.get_text())
        show("h1 by id", soup.find(id="title").get_text())
        rows = soup.find_all("tr", class_="row")
        show("row count", len(rows))

        # CSS selectors with select() / select_one() are the most flexible.
        show("css select", [td.get_text() for td in soup.select("tr.row td:first-child")])
        show("select_one", soup.select_one("#q tr.row td:nth-of-type(2)").get_text())

        # Attributes.
        links = [a["href"] for a in soup.find_all("a", href=True)]
        show("links", links)

        # Turn a table into a list of dicts.
        header = [th.get_text(strip=True) for th in soup.select("#q th")]
        table = [
            dict(zip(header, [td.get_text(strip=True) for td in tr.find_all("td")]))
            for tr in soup.select("#q tr.row")
        ]
        show("table rows", table)

        # Clean and convert values.
        for row in table:
            row["Price"] = float(row["Price"])
            row["Change"] = float(row["Change"].rstrip("%")) / 100
        show("typed rows", table[0])

        # Navigate the tree.
        first_td = soup.select_one("td")
        show("parent tag", first_td.parent.name)
        show("next_sibling text", first_td.find_next_sibling("td").get_text())
    else:
        print("beautifulsoup4 not installed (pip install beautifulsoup4); using html.parser from stdlib.")

    # The standard library has a basic HTML parser too (no extra install).
    from html.parser import HTMLParser

    class LinkCollector(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                for name, value in attrs:
                    if name == "href":
                        self.links.append(value)

    collector = LinkCollector()
    collector.feed(html)
    show("stdlib parser links", collector.links)

    # pandas can read HTML tables in one line (needs lxml or bs4+html5lib).
    if HAVE_PANDAS:
        try:
            tables = pd.read_html(io.StringIO(html))
            show("pd.read_html shape", tables[0].shape)
        except Exception as err:
            show("pd.read_html unavailable", type(err).__name__)

    # Resolve relative links against the page URL.
    from urllib.parse import urljoin
    page_url = "https://example.com/markets/"
    show("absolute links", [urljoin(page_url, href) for href in ["/a", "b", "https://other.com/b"]])

    # Extract embedded JSON (very common in modern sites): find script tags.
    page = '<script id="data" type="application/json">{"symbols": ["AAPL", "MSFT"]}</script>'
    m = re.search(r'<script id="data"[^>]*>(.*?)</script>', page, re.DOTALL)
    show("embedded JSON", json.loads(m.group(1)))

    # Typical scraping loop skeleton (not executed):
    #   session = requests.Session()
    #   for url in urls:
    #       resp = session.get(url, timeout=10)
    #       if resp.status_code == 429:
    #           time.sleep(int(resp.headers.get("Retry-After", 30)))
    #           continue
    #       resp.raise_for_status()
    #       soup = BeautifulSoup(resp.text, "lxml")
    #       rows.extend(parse_rows(soup))
    #       time.sleep(random.uniform(1, 3))       # polite jittered delay

    # Pages that build content with JavaScript will not appear in requests'
    # response. Look in the browser's Network tab for the JSON API the page calls
    # and request THAT, or use a browser automation tool (playwright / selenium).

    # Normalise scraped text: collapse whitespace, strip non-breaking spaces.
    dirty = "  Price:\xa0 190.10 \n USD "
    show("clean text", re.sub(r"\s+", " ", dirty.replace("\xa0", " ")).strip())

    # Deduplicate scraped records by a key.
    records = [{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "a-dup"}]
    unique = list({r["id"]: r for r in records}.values())
    show("dedupe by id (last wins)", unique)

    # Save mined data incrementally so a crash does not lose everything.
    out = Path(tempfile.mkdtemp()) / "mined.jsonl"
    with open(out, "a", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")
    show("appended jsonl lines", len(out.read_text(encoding="utf-8").splitlines()))


# ============================================================================
# s22  SQL WITH sqlite3 (runnable stand-in for MySQL)
# ============================================================================

def s22_sql_sqlite():
    banner("s22  SQL with sqlite3 - parameterized queries")

    # sqlite3 ships with Python; the DB-API patterns are nearly identical to MySQL.
    # ":memory:" creates a temporary in-RAM database.
    conn = sqlite3.connect(":memory:")

    # row_factory = sqlite3.Row lets you access columns by name.
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # DDL: create tables. IF NOT EXISTS makes scripts re-runnable.
    cur.executescript("""
        CREATE TABLE IF NOT EXISTS symbols (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker  TEXT NOT NULL UNIQUE,
            name    TEXT,
            sector  TEXT
        );
        CREATE TABLE IF NOT EXISTS prices (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol_id  INTEGER NOT NULL REFERENCES symbols(id),
            trade_date TEXT    NOT NULL,
            close      REAL    NOT NULL,
            volume     INTEGER,
            UNIQUE (symbol_id, trade_date)
        );
        CREATE INDEX IF NOT EXISTS idx_prices_date ON prices(trade_date);
    """)

    # INSERT with placeholders. NEVER build SQL with f-strings from user data.
    cur.execute("INSERT INTO symbols (ticker, name, sector) VALUES (?, ?, ?)",
                ("AAPL", "Apple Inc.", "Technology"))

    # executemany inserts many rows efficiently.
    cur.executemany(
        "INSERT INTO symbols (ticker, name, sector) VALUES (?, ?, ?)",
        [("MSFT", "Microsoft", "Technology"),
         ("XOM", "Exxon Mobil", "Energy"),
         ("JPM", "JPMorgan Chase", "Financials")],
    )

    # Generate some synthetic prices.
    random.seed(1)
    price_rows = []
    for sym_id in range(1, 5):
        px = 100.0
        for day in range(30):
            px *= 1 + random.gauss(0.0005, 0.015)
            d = (date(2024, 1, 1) + timedelta(days=day)).isoformat()
            price_rows.append((sym_id, d, round(px, 2), random.randint(1_000, 9_000)))
    cur.executemany(
        "INSERT INTO prices (symbol_id, trade_date, close, volume) VALUES (?, ?, ?, ?)",
        price_rows,
    )
    conn.commit()     # nothing is permanent until you commit
    show("rows in prices", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0])

    # SELECT with a parameter. fetchone / fetchall / fetchmany.
    cur.execute("SELECT * FROM symbols WHERE ticker = ?", ("AAPL",))
    row = cur.fetchone()
    show("row as dict", dict(row))
    show("row['name']", row["name"])

    cur.execute("SELECT ticker FROM symbols ORDER BY ticker")
    show("fetchall tickers", [r["ticker"] for r in cur.fetchall()])

    # IN clause: build the placeholder list, still pass values as parameters.
    tickers = ["AAPL", "XOM"]
    placeholders = ",".join("?" * len(tickers))
    cur.execute(f"SELECT ticker, sector FROM symbols WHERE ticker IN ({placeholders})", tickers)
    show("IN clause", [tuple(r) for r in cur.fetchall()])

    # Table and column NAMES cannot be parameters; validate against an allow-list.
    ALLOWED_SORT = {"ticker", "name", "sector"}
    sort_col = "sector"
    if sort_col not in ALLOWED_SORT:
        raise ValueError("bad sort column")
    cur.execute(f"SELECT ticker FROM symbols ORDER BY {sort_col}, ticker")
    show("ORDER BY allowed col", [r[0] for r in cur.fetchall()])

    # JOIN, WHERE, ORDER BY, LIMIT.
    cur.execute("""
        SELECT s.ticker, p.trade_date, p.close
        FROM prices p
        JOIN symbols s ON s.id = p.symbol_id
        WHERE s.ticker = ? AND p.trade_date >= ?
        ORDER BY p.trade_date DESC
        LIMIT 3
    """, ("AAPL", "2024-01-10"))
    show("join latest 3", [(r["trade_date"], r["close"]) for r in cur.fetchall()])

    # Aggregates and GROUP BY / HAVING.
    cur.execute("""
        SELECT s.sector, COUNT(DISTINCT s.id) AS n_symbols,
               ROUND(AVG(p.close), 2) AS avg_close,
               MAX(p.close) AS max_close
        FROM prices p JOIN symbols s ON s.id = p.symbol_id
        GROUP BY s.sector
        HAVING COUNT(*) > 10
        ORDER BY avg_close DESC
    """)
    for r in cur.fetchall():
        show(f"sector {r['sector']}", (r["n_symbols"], r["avg_close"], r["max_close"]))

    # Window functions: moving average and previous-row comparison (SQLite 3.25+).
    cur.execute("""
        SELECT trade_date, close,
               ROUND(AVG(close) OVER (ORDER BY trade_date ROWS BETWEEN 4 PRECEDING AND CURRENT ROW), 2) AS ma5,
               LAG(close) OVER (ORDER BY trade_date) AS prev_close
        FROM prices WHERE symbol_id = 1
        ORDER BY trade_date LIMIT 6
    """)
    show("window rows", [tuple(r) for r in cur.fetchall()][4:6])

    # CTE (WITH): name a subquery to make big queries readable.
    cur.execute("""
        WITH latest AS (
            SELECT symbol_id, MAX(trade_date) AS d FROM prices GROUP BY symbol_id
        )
        SELECT s.ticker, p.close
        FROM latest l
        JOIN prices p  ON p.symbol_id = l.symbol_id AND p.trade_date = l.d
        JOIN symbols s ON s.id = p.symbol_id
        ORDER BY s.ticker
    """)
    show("latest close per symbol", [(r["ticker"], r["close"]) for r in cur.fetchall()])

    # UPDATE / DELETE: always include a WHERE clause; check rowcount.
    cur.execute("UPDATE symbols SET sector = ? WHERE ticker = ?", ("Tech", "AAPL"))
    show("rows updated", cur.rowcount)
    cur.execute("DELETE FROM prices WHERE trade_date < ?", ("2024-01-05",))
    show("rows deleted", cur.rowcount)
    conn.commit()

    # UPSERT: insert, or update if the unique key already exists.
    cur.execute("""
        INSERT INTO prices (symbol_id, trade_date, close, volume) VALUES (?, ?, ?, ?)
        ON CONFLICT (symbol_id, trade_date) DO UPDATE SET close = excluded.close
    """, (1, "2024-01-10", 999.99, 1))
    cur.execute("SELECT close FROM prices WHERE symbol_id=1 AND trade_date='2024-01-10'")
    show("upserted close", cur.fetchone()[0])

    # Transactions: all-or-nothing. A with-block commits on success, rolls back on error.
    try:
        with conn:
            conn.execute("INSERT INTO symbols (ticker) VALUES (?)", ("TEST1",))
            conn.execute("INSERT INTO symbols (ticker) VALUES (?)", ("AAPL",))   # violates UNIQUE
    except sqlite3.IntegrityError as err:
        show("rolled back", err)
    cur.execute("SELECT COUNT(*) FROM symbols WHERE ticker='TEST1'")
    show("TEST1 present after rollback", cur.fetchone()[0])

    # Named placeholders make long statements clearer.
    cur.execute("SELECT ticker FROM symbols WHERE sector = :sector AND ticker LIKE :pattern",
                {"sector": "Technology", "pattern": "M%"})
    show("named params", [r[0] for r in cur.fetchall()])

    # LIKE needs the wildcard INSIDE the parameter value, not in the SQL string.
    term = "Exx"
    cur.execute("SELECT ticker FROM symbols WHERE name LIKE ?", (f"%{term}%",))
    show("LIKE", [r[0] for r in cur.fetchall()])

    # Inspect the schema; EXPLAIN QUERY PLAN shows whether an index is used.
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    show("tables", [r[0] for r in cur.fetchall() if not r[0].startswith("sqlite_")])
    cur.execute("EXPLAIN QUERY PLAN SELECT * FROM prices WHERE trade_date = ?", ("2024-01-10",))
    show("plan", [r[3] for r in cur.fetchall()])

    # Iterate a cursor directly to stream large result sets.
    total = 0
    for r in conn.execute("SELECT close FROM prices"):
        total += r["close"]
    show("streamed sum", round(total, 2))

    # Adapters: store dates/Decimals as text and convert on the way back.
    show("sqlite3 version", sqlite3.sqlite_version)

    # Load a query straight into pandas when pandas is installed.
    if HAVE_PANDAS:
        df = pd.read_sql_query(
            "SELECT trade_date, close FROM prices WHERE symbol_id = ? ORDER BY trade_date",
            conn, params=(2,), parse_dates=["trade_date"],
        )
        show("read_sql_query", df.shape)
        # DataFrame.to_sql writes a DataFrame into a table.
        df.to_sql("prices_copy", conn, if_exists="replace", index=False)
        show("to_sql rows", conn.execute("SELECT COUNT(*) FROM prices_copy").fetchone()[0])

    # Always close connections.
    conn.close()

    # The classic injection mistake, shown ONLY as the pattern to avoid:
    #   cur.execute(f"SELECT * FROM users WHERE name = '{user_input}'")   # NEVER
    #   cur.execute("SELECT * FROM users WHERE name = ?", (user_input,))  # correct
    # sqlite uses ?, MySQL drivers use %s (it is NOT string formatting; the driver binds it).


# ============================================================================
# s23  MYSQL: connector, pymysql, SQLAlchemy  (code only; needs a server)
# ============================================================================

# These functions are DEFINED but not called by default. Fill in credentials
# (preferably from environment variables) and call them yourself.

def mysql_settings():
    # Keep credentials out of source code: read them from the environment.
    return {
        "host": os.environ.get("MYSQL_HOST", "localhost"),
        "port": int(os.environ.get("MYSQL_PORT", "3306")),
        "user": os.environ.get("MYSQL_USER", "root"),
        "password": os.environ.get("MYSQL_PASSWORD", ""),
        "database": os.environ.get("MYSQL_DB", "finance"),
    }


def mysql_connector_example():
    # mysql-connector-python: Oracle's official pure-Python driver.
    import mysql.connector

    conn = mysql.connector.connect(**mysql_settings(), charset="utf8mb4", autocommit=False)

    # dictionary=True returns each row as a dict (like sqlite3.Row).
    cur = conn.cursor(dictionary=True)

    # DDL for MySQL: note ENGINE, DECIMAL for money, and utf8mb4 for full Unicode.
    cur.execute("""
        CREATE TABLE IF NOT EXISTS prices (
            id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
            ticker     VARCHAR(12)    NOT NULL,
            trade_date DATE           NOT NULL,
            open       DECIMAL(14,4)  NULL,
            high       DECIMAL(14,4)  NULL,
            low        DECIMAL(14,4)  NULL,
            close      DECIMAL(14,4)  NOT NULL,
            volume     BIGINT UNSIGNED NULL,
            UNIQUE KEY uq_ticker_date (ticker, trade_date),
            KEY idx_date (trade_date)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)

    # MySQL drivers use %s as the placeholder for EVERY type (not just strings).
    cur.execute("SELECT * FROM prices WHERE ticker = %s AND trade_date >= %s",
                ("AAPL", "2024-01-01"))
    rows = cur.fetchall()

    # executemany batches INSERTs into a multi-row statement (fast).
    data = [("AAPL", "2024-01-02", 185.64), ("AAPL", "2024-01-03", 184.25)]
    cur.executemany(
        "INSERT INTO prices (ticker, trade_date, close) VALUES (%s, %s, %s)", data)

    # UPSERT in MySQL: ON DUPLICATE KEY UPDATE.
    cur.executemany("""
        INSERT INTO prices (ticker, trade_date, close) VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE close = VALUES(close)
    """, data)

    # Commit / rollback explicitly when autocommit is off.
    try:
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()
    return rows


def mysql_pymysql_example():
    # PyMySQL: popular pure-Python driver with the same DB-API style.
    import pymysql
    import pymysql.cursors

    conn = pymysql.connect(
        **mysql_settings(),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
    # "with conn" is NOT guaranteed to close in every version: use contextlib.closing.
    with contextlib.closing(conn):
        with conn.cursor() as cur:
            cur.execute("SELECT ticker, close FROM prices WHERE trade_date = %s", ("2024-01-02",))
            result = cur.fetchall()
        conn.commit()
    return result


def mysql_pool_example():
    # Connection pooling avoids paying the connect cost for every query.
    import mysql.connector.pooling
    pool = mysql.connector.pooling.MySQLConnectionPool(
        pool_name="mypool", pool_size=5, **mysql_settings())
    conn = pool.get_connection()       # borrow
    try:
        cur = conn.cursor()
        cur.execute("SELECT 1")
        return cur.fetchone()
    finally:
        conn.close()                   # returns it to the pool


def mysql_sqlalchemy_example():
    # SQLAlchemy: engines, connection pooling, and (optionally) an ORM.
    import sqlalchemy as sa
    from sqlalchemy import text

    s = mysql_settings()
    from urllib.parse import quote_plus
    url = (f"mysql+pymysql://{s['user']}:{quote_plus(s['password'])}"
           f"@{s['host']}:{s['port']}/{s['database']}?charset=utf8mb4")
    engine = sa.create_engine(url, pool_size=5, max_overflow=10, pool_recycle=1800, pool_pre_ping=True)

    # Core: text() with :named bind parameters (safe from injection).
    with engine.begin() as conn:               # begin() commits on success, rolls back on error
        rows = conn.execute(
            text("SELECT ticker, close FROM prices WHERE ticker = :t AND trade_date >= :d"),
            {"t": "AAPL", "d": "2024-01-01"},
        ).mappings().all()

    # pandas + SQLAlchemy engine: the most convenient pair for analysis.
    if HAVE_PANDAS:
        df = pd.read_sql(
            text("SELECT trade_date, close FROM prices WHERE ticker = :t ORDER BY trade_date"),
            engine, params={"t": "AAPL"}, parse_dates=["trade_date"],
        )
        # to_sql with chunksize and method="multi" is much faster for bulk loads.
        df.assign(ticker="AAPL").to_sql(
            "prices_staging", engine, if_exists="append", index=False,
            chunksize=5_000, method="multi",
        )

    # ORM (declarative models) example.
    from sqlalchemy.orm import declarative_base, Session
    Base = declarative_base()

    class Price(Base):
        __tablename__ = "orm_prices"
        id = sa.Column(sa.BigInteger, primary_key=True, autoincrement=True)
        ticker = sa.Column(sa.String(12), nullable=False, index=True)
        trade_date = sa.Column(sa.Date, nullable=False)
        close = sa.Column(sa.Numeric(14, 4), nullable=False)

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Price(ticker="AAPL", trade_date=date(2024, 1, 2), close=Decimal("185.6400")))
        session.commit()
        latest = session.query(Price).filter(Price.ticker == "AAPL").order_by(Price.trade_date.desc()).first()
    return rows, latest


def s23_mysql_notes():
    banner("s23  MySQL notes (code only; needs a running server)")

    # Show which drivers are installed so you know which example you can run.
    show("mysql-connector installed", HAVE_MYSQL_CONNECTOR)
    show("pymysql installed", HAVE_PYMYSQL)
    show("sqlalchemy installed", HAVE_SQLALCHEMY)

    # MySQL habits worth keeping (short checklist):
    notes = [
        "Use %s placeholders for every parameter type; never format values into SQL.",
        "Use DECIMAL(p,s) for money and prices; DOUBLE/FLOAT for statistical data only.",
        "Use utf8mb4 for the charset so emoji and all languages store correctly.",
        "Add a UNIQUE key on natural keys (ticker, trade_date) and use ON DUPLICATE KEY UPDATE.",
        "Index the columns you filter and join on; check with EXPLAIN.",
        "Bulk insert with executemany or multi-row INSERT; commit once per batch, not per row.",
        "Store timestamps in UTC (DATETIME or TIMESTAMP) and convert at the edges.",
        "Close cursors and connections (try/finally, contextlib.closing, or a pool).",
        "Grant the application user only the privileges it needs.",
        "Read credentials from environment variables or a config file kept out of git.",
    ]
    for i, note in enumerate(notes, 1):
        show(f"note {i}", note)

    # Convert MySQL DECIMAL (returned as decimal.Decimal) when mixing with floats.
    px = Decimal("185.6400")
    show("Decimal -> float", float(px))
    show("Decimal * Decimal", px * Decimal("10"))

    # Row batches for huge result sets (server-side iteration pattern).
    def fetch_in_batches(cursor, size=1000):
        while True:
            rows = cursor.fetchmany(size)
            if not rows:
                break
            yield from rows

    show("fetch_in_batches defined", callable(fetch_in_batches))

    # Chunked inserts from an iterable of rows.
    def insert_chunks(conn, sql, rows, chunk=1000):
        cur = conn.cursor()
        batch = []
        for row in rows:
            batch.append(row)
            if len(batch) >= chunk:
                cur.executemany(sql, batch)
                batch.clear()
        if batch:
            cur.executemany(sql, batch)
        conn.commit()

    show("insert_chunks defined", callable(insert_chunks))

    # Handling MySQL errors by number (mysql.connector.errors / pymysql.err).
    #   1062 duplicate entry, 1045 access denied, 1049 unknown database,
    #   1213 deadlock (retry the transaction), 2006 server has gone away (reconnect).
    show("deadlock retry pattern", "catch error 1213, rollback, sleep, retry a few times")


# ============================================================================
# s24  NUMPY
# ============================================================================

def s24_numpy():
    banner("s24  numpy")
    if not HAVE_NUMPY:
        print("numpy is not installed (pip install numpy); skipping.")
        return

    # numpy arrays are fixed-type, vectorized, and far faster than lists for math.
    a = np.array([1, 2, 3, 4, 5])
    f = np.array([1.5, 2.5, 3.5])
    show("array", a)
    show("dtype / shape / ndim", (a.dtype, a.shape, a.ndim))

    # Creation helpers.
    show("zeros", np.zeros(3))
    show("ones((2,2))", np.ones((2, 2)).tolist())
    show("arange(0, 10, 3)", np.arange(0, 10, 3))
    show("linspace(0, 1, 5)", np.linspace(0, 1, 5))
    show("eye(2)", np.eye(2).tolist())
    show("full", np.full((2, 2), 7).tolist())

    # Vectorized math: operations apply element-wise, no loops needed.
    show("a * 2", a * 2)
    show("a ** 2", a ** 2)
    show("a + a", a + a)
    show("np.sqrt(a)", np.sqrt(a).round(3))
    show("np.exp / np.log", (np.exp(1).round(3), np.log(np.e)))

    # Aggregations.
    show("sum / mean / std", (a.sum(), a.mean(), a.std().round(4)))
    show("min / max / argmax", (a.min(), a.max(), a.argmax()))
    show("cumsum", a.cumsum())
    show("cumprod", a.cumprod())
    show("median / percentile", (np.median(a), np.percentile(a, 90)))
    show("var (ddof=1 sample)", a.var(ddof=1))

    # Indexing and slicing.
    show("a[1:4]", a[1:4])
    show("a[::-1]", a[::-1])
    show("a[[0, 2, 4]] fancy", a[[0, 2, 4]])

    # Boolean masks filter data.
    mask = a > 2
    show("mask", mask)
    show("a[mask]", a[a > 2])
    show("a[(a > 1) & (a < 5)]", a[(a > 1) & (a < 5)])        # use & | ~ not and/or/not
    a_copy = a.copy()
    a_copy[a_copy > 3] = 0
    show("assign by mask", a_copy)

    # np.where: vectorized if/else.
    show("np.where", np.where(a % 2 == 0, "even", "odd"))

    # 2D arrays (matrices).
    m = np.array([[1, 2, 3], [4, 5, 6]])
    show("m.shape", m.shape)
    show("m[1, 2]", m[1, 2])
    show("m[:, 1] column", m[:, 1])
    show("m[0] row", m[0])
    show("sum axis=0 (columns)", m.sum(axis=0))
    show("sum axis=1 (rows)", m.sum(axis=1))
    show("m.T", m.T.tolist())
    show("reshape", np.arange(6).reshape(2, 3).tolist())
    show("flatten", m.flatten())

    # Broadcasting: arrays of different shapes combine when dimensions are compatible.
    show("broadcast row", (m + np.array([10, 20, 30])).tolist())
    show("broadcast column", (m + np.array([[100], [200]])).tolist())

    # Matrix math.
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[0, 1], [1, 0]])
    show("A @ B (matmul)", (A @ B).tolist())
    show("np.dot", np.dot([1, 2, 3], [4, 5, 6]))
    show("det", round(np.linalg.det(A), 3))
    show("inv", np.linalg.inv(A).round(2).tolist())
    show("solve Ax=b", np.linalg.solve(A, np.array([5, 6])).round(3))
    show("eigenvalues", np.linalg.eigvals(A).round(3))

    # Stacking and splitting.
    show("vstack", np.vstack([a[:2], a[2:4]]).tolist())
    show("hstack", np.hstack([a[:2], a[2:4]]))
    show("concatenate", np.concatenate([a, a]))
    show("split", [x.tolist() for x in np.split(np.arange(6), 3)])

    # Random numbers: use a Generator with a seed for reproducibility.
    rng = np.random.default_rng(42)
    show("rng.random(3)", rng.random(3).round(3))
    show("rng.integers", rng.integers(0, 10, size=5))
    show("rng.normal(0,1,3)", rng.normal(0, 1, 3).round(3))
    show("rng.choice", rng.choice(["a", "b", "c"], size=4))

    # Missing data: NaN-aware functions.
    x = np.array([1.0, np.nan, 3.0])
    show("sum with nan", np.sum(x))
    show("nansum / nanmean", (np.nansum(x), np.nanmean(x)))
    show("isnan", np.isnan(x))

    # Sorting and searching.
    unsorted = np.array([3, 1, 4, 1, 5, 9, 2, 6])
    show("sort", np.sort(unsorted))
    show("argsort", np.argsort(unsorted))
    show("unique with counts", [x.tolist() for x in np.unique(unsorted, return_counts=True)])
    show("searchsorted", np.searchsorted(np.sort(unsorted), 4))
    show("diff", np.diff(unsorted))

    # Rolling window math with convolution or stride tricks.
    prices = np.array([10, 11, 12, 11, 13, 14, 15], dtype=float)
    window = 3
    sma = np.convolve(prices, np.ones(window) / window, mode="valid")
    show("moving average (convolve)", sma.round(3))

    # Returns from prices.
    simple_returns = prices[1:] / prices[:-1] - 1
    log_returns = np.diff(np.log(prices))
    show("simple returns", simple_returns.round(4))
    show("log returns", log_returns.round(4))

    # Correlation and covariance.
    x1 = np.array([1, 2, 3, 4, 5], dtype=float)
    y1 = np.array([2, 4, 5, 4, 5], dtype=float)
    show("corrcoef", np.corrcoef(x1, y1)[0, 1].round(4))
    show("cov matrix", np.cov(x1, y1).round(3).tolist())

    # Polynomial fit (linear regression with one variable).
    slope, intercept = np.polyfit(x1, y1, 1)
    show("polyfit slope/intercept", (round(slope, 3), round(intercept, 3)))

    # dtypes and casting.
    show("astype int", np.array([1.9, 2.1]).astype(int))
    show("dtype float32", np.array([1, 2], dtype=np.float32).dtype)

    # Memory-efficient views vs copies: slices are VIEWS, changes affect the original.
    base = np.arange(5)
    view = base[1:3]
    view[0] = 99
    show("view modifies base", base)

    # Save and load arrays.
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "arr.npy"
        np.save(p, a)
        show("np.load", np.load(p))

    # Performance: vectorized vs Python loop.
    big = np.arange(1_000_000)
    t0 = time.perf_counter()
    total_np = (big * 2).sum()
    t_np = time.perf_counter() - t0
    t0 = time.perf_counter()
    total_py = sum(x * 2 for x in range(1_000_000))
    t_py = time.perf_counter() - t0
    show("same result", total_np == total_py)
    show("numpy vs python (s)", (round(t_np, 4), round(t_py, 4)))


# ============================================================================
# s25  PANDAS
# ============================================================================

def make_price_frame(n=60, seed=0, start="2024-01-01"):
    # Helper: build a synthetic daily OHLCV DataFrame for demos.
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(start=start, periods=n)       # business days only
    close = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.012, n)))
    df = pd.DataFrame({
        "open": close * (1 + rng.normal(0, 0.002, n)),
        "high": close * (1 + np.abs(rng.normal(0, 0.006, n))),
        "low": close * (1 - np.abs(rng.normal(0, 0.006, n))),
        "close": close,
        "volume": rng.integers(1_000_000, 5_000_000, n),
    }, index=dates)
    df.index.name = "date"
    return df.round(2)


def s25_pandas():
    banner("s25  pandas")
    if not (HAVE_PANDAS and HAVE_NUMPY):
        print("pandas/numpy not installed (pip install pandas numpy); skipping.")
        return

    # Display options for readable output.
    pd.set_option("display.width", 100)
    pd.set_option("display.max_columns", 12)

    # A DataFrame is a table of labelled columns (each column is a Series).
    df = pd.DataFrame({
        "ticker": ["AAPL", "MSFT", "XOM", "JPM", "NVDA"],
        "sector": ["Tech", "Tech", "Energy", "Financials", "Tech"],
        "price": [190.1, 410.2, 105.5, 195.0, 880.0],
        "shares": [10, 5, 40, 12, 2],
    })
    show("shape", df.shape)
    show("columns", list(df.columns))
    show("dtypes", df.dtypes.astype(str).to_dict())
    print(df.head(3))

    # Quick inspection helpers.
    df.info(buf=io.StringIO())
    show("describe price mean", df["price"].describe()["mean"].round(2))
    show("nunique sector", df["sector"].nunique())
    show("value_counts", df["sector"].value_counts().to_dict())

    # Selecting columns: single name -> Series; list -> DataFrame.
    show("df['price'] type", type(df["price"]).__name__)
    show("df[['ticker','price']] shape", df[["ticker", "price"]].shape)

    # Selecting rows: loc is label-based; iloc is position-based.
    show("iloc[0]", df.iloc[0].to_dict())
    show("iloc[1:3, 0:2]", df.iloc[1:3, 0:2].values.tolist())
    show("loc[0, 'price']", df.loc[0, "price"])

    # Boolean filtering; combine with & | ~ and parentheses.
    show("price > 150", df[df["price"] > 150]["ticker"].tolist())
    show("Tech and price<500", df[(df["sector"] == "Tech") & (df["price"] < 500)]["ticker"].tolist())
    show("isin", df[df["ticker"].isin(["XOM", "JPM"])]["ticker"].tolist())
    show("query()", df.query("sector == 'Tech' and shares >= 5")["ticker"].tolist())
    show("str.startswith", df[df["ticker"].str.startswith("M")]["ticker"].tolist())

    # New columns are vectorized.
    df["value"] = df["price"] * df["shares"]
    df["weight"] = df["value"] / df["value"].sum()
    df["size"] = pd.cut(df["value"], bins=[0, 2000, 5000, np.inf], labels=["small", "mid", "large"])
    show("value", df["value"].tolist())
    show("weights sum", round(df["weight"].sum(), 6))
    show("size", df["size"].astype(str).tolist())

    # assign() makes a new DataFrame (good for chaining).
    out = df.assign(price_k=lambda d: d["price"] / 1000).drop(columns=["weight"])
    show("assign/drop columns", list(out.columns))

    # np.where / apply for conditional columns.
    df["tier"] = np.where(df["price"] > 300, "high", "low")
    df["ticker_lower"] = df["ticker"].apply(str.lower)
    show("tier", df["tier"].tolist())

    # Sorting.
    show("sort by value desc", df.sort_values("value", ascending=False)["ticker"].tolist())
    show("sort by two cols", df.sort_values(["sector", "price"], ascending=[True, False])["ticker"].tolist())
    show("nlargest(2)", df.nlargest(2, "value")["ticker"].tolist())

    # Renaming, dropping, resetting the index.
    renamed = df.rename(columns={"price": "px"})
    show("renamed", "px" in renamed.columns)
    show("reset_index", df.sort_values("price").reset_index(drop=True).index.tolist())
    indexed = df.set_index("ticker")
    show("indexed loc", indexed.loc["AAPL", "price"])

    # groupby: split-apply-combine.
    grp = df.groupby("sector")["value"].sum()
    show("groupby sum", grp.round(1).to_dict())
    agg = df.groupby("sector").agg(
        n=("ticker", "count"),
        total_value=("value", "sum"),
        avg_price=("price", "mean"),
    ).round(2)
    print(agg)

    # transform keeps the original shape (e.g. share within group).
    df["sector_share"] = df["value"] / df.groupby("sector")["value"].transform("sum")
    show("transform", df["sector_share"].round(3).tolist())

    # pivot_table / crosstab summarise by two keys.
    pt = pd.pivot_table(df, index="sector", columns="tier", values="value", aggfunc="sum", fill_value=0)
    show("pivot_table shape", pt.shape)

    # Merge / join: like SQL joins.
    names = pd.DataFrame({"ticker": ["AAPL", "MSFT", "XOM"], "name": ["Apple", "Microsoft", "Exxon"]})
    inner = df.merge(names, on="ticker", how="inner")
    left = df.merge(names, on="ticker", how="left")
    show("inner / left rows", (len(inner), len(left)))
    show("left missing names", left["name"].isna().sum())

    # concat stacks frames vertically (axis=0) or sideways (axis=1).
    stacked = pd.concat([df.head(2), df.tail(2)], ignore_index=True)
    show("concat rows", len(stacked))

    # Missing data.
    messy = pd.DataFrame({"a": [1, None, 3, None], "b": ["x", "y", None, "z"]})
    show("isna sum", messy.isna().sum().to_dict())
    show("dropna rows", len(messy.dropna()))
    show("fillna", messy["a"].fillna(0).tolist())
    show("ffill", messy["a"].ffill().tolist())
    show("interpolate", messy["a"].interpolate().tolist())

    # Type conversion.
    raw = pd.Series(["1", "2", "x", "4"])
    show("to_numeric coerce", pd.to_numeric(raw, errors="coerce").tolist())
    show("astype", pd.Series([1.9, 2.1]).astype(int).tolist())

    # String methods on a column.
    s = pd.Series([" Apple Inc. ", "microsoft corp", None])
    show("str.strip.title", s.str.strip().str.title().tolist())
    show("str.contains", s.str.contains("corp", na=False).tolist())
    show("str.extract", pd.Series(["AAPL-2024", "MSFT-2023"]).str.extract(r"(\d{4})")[0].tolist())

    # Dedupe.
    d = pd.DataFrame({"k": [1, 1, 2], "v": ["a", "b", "c"]})
    show("drop_duplicates", d.drop_duplicates(subset="k", keep="last")["v"].tolist())

    # ---- Time series -------------------------------------------------------

    prices = make_price_frame(n=90)
    show("index type", type(prices.index).__name__)
    print(prices.head(3))

    # Slice by date strings.
    show("2024-02 rows", len(prices.loc["2024-02"]))
    show("date slice", len(prices.loc["2024-01-15":"2024-02-15"]))

    # Daily returns.
    prices["ret"] = prices["close"].pct_change()
    prices["log_ret"] = np.log(prices["close"]).diff()
    show("first return is NaN", pd.isna(prices["ret"].iloc[0]))

    # Rolling windows.
    prices["sma20"] = prices["close"].rolling(20).mean()
    prices["vol20"] = prices["ret"].rolling(20).std()
    prices["ema12"] = prices["close"].ewm(span=12, adjust=False).mean()
    show("sma20 first valid index", prices["sma20"].first_valid_index().date())

    # shift lags values; diff is value minus previous value.
    prices["prev_close"] = prices["close"].shift(1)
    prices["chg"] = prices["close"].diff()
    show("shift/diff agree", np.allclose((prices["close"] - prices["prev_close"]).dropna(),
                                          prices["chg"].dropna()))

    # resample changes frequency (like groupby for time).
    weekly = prices["close"].resample("W").last()
    # "ME" (month end) needs pandas 2.2+; older versions call it "M".
    month_alias = "ME" if tuple(int(x) for x in pd.__version__.split(".")[:2]) >= (2, 2) else "M"
    monthly = prices.resample(month_alias).agg({"open": "first", "high": "max", "low": "min",
                                                "close": "last", "volume": "sum"})
    show("weekly points", len(weekly))
    show("monthly bars", len(monthly))

    # cummax/cummin for drawdowns; expanding for running stats.
    running_max = prices["close"].cummax()
    prices["drawdown"] = prices["close"] / running_max - 1
    show("max drawdown", round(prices["drawdown"].min(), 4))

    # Business-day calendar math and reindexing to fill gaps.
    full = pd.date_range("2024-01-01", "2024-01-10", freq="D")
    daily = prices["close"].reindex(full).ffill()
    show("reindex length", len(daily))

    # Datetime accessors on a column.
    dts = pd.Series(pd.to_datetime(["2024-03-15", "2024-12-25"]))
    show("dt accessors", (dts.dt.year.tolist(), dts.dt.day_name().tolist()))

    # Parse dates when reading CSV: parse_dates and index_col.
    csv_text = "date,close\n2024-01-02,185.64\n2024-01-03,184.25\n"
    from_csv = pd.read_csv(io.StringIO(csv_text), parse_dates=["date"], index_col="date")
    show("read_csv indexed", from_csv.index.dtype)

    # Reading/writing files.
    with tempfile.TemporaryDirectory() as tmp:
        csv_path = Path(tmp) / "prices.csv"
        prices[["open", "high", "low", "close", "volume"]].to_csv(csv_path)
        back = pd.read_csv(csv_path, parse_dates=["date"], index_col="date")
        show("csv round trip rows", len(back))
        json_path = Path(tmp) / "p.json"
        prices[["close"]].head(3).to_json(json_path, orient="records")
        show("to_json", json_path.read_text(encoding="utf-8")[:40])
        try:
            prices.head(3).to_parquet(Path(tmp) / "p.parquet")
            show("parquet written", True)
        except Exception as err:
            show("parquet needs pyarrow", type(err).__name__)

    # Large CSVs: read in chunks to limit memory.
    big_text = "x\n" + "\n".join(str(i) for i in range(1000))
    total = 0
    for chunk in pd.read_csv(io.StringIO(big_text), chunksize=250):
        total += chunk["x"].sum()
    show("chunked sum", total)

    # Efficient dtypes for large frames.
    cat = pd.Series(["a", "b", "a", "b"] * 1000).astype("category")
    show("category memory smaller", cat.memory_usage(deep=True) < pd.Series(["a", "b"] * 2000).memory_usage(deep=True))

    # Multiple tickers in "long" format, then pivot to "wide".
    frames = []
    for i, sym in enumerate(["AAPL", "MSFT", "XOM"]):
        f = make_price_frame(n=10, seed=i)[["close"]].reset_index()
        f["ticker"] = sym
        frames.append(f)
    long_df = pd.concat(frames, ignore_index=True)
    wide = long_df.pivot(index="date", columns="ticker", values="close")
    show("wide shape", wide.shape)
    show("wide returns shape", wide.pct_change().dropna().shape)
    show("melt back to long", wide.reset_index().melt(id_vars="date").shape)

    # Correlation matrix of returns.
    corr = wide.pct_change().corr()
    show("corr shape", corr.shape)

    # apply with axis=1 for row-wise logic (slow; prefer vectorized).
    wide2 = wide.copy()
    wide2["spread"] = wide2.apply(lambda r: r["AAPL"] - r["MSFT"], axis=1)
    show("row-wise apply", len(wide2))

    # Method chaining reads like a recipe.
    result = (
        long_df
        .query("ticker != 'XOM'")
        .assign(ret=lambda d: d.groupby("ticker")["close"].pct_change())
        .dropna(subset=["ret"])
        .groupby("ticker")["ret"]
        .agg(["mean", "std"])
        .round(5)
    )
    print(result)

    # Convert to other Python structures.
    show("to_dict records", df[["ticker", "price"]].head(2).to_dict("records"))
    show("to_numpy shape", df[["price", "shares"]].to_numpy().shape)
    show("tolist", df["ticker"].tolist()[:2])

    # Styling for display: formatting numbers in a string table.
    print(df[["ticker", "price", "weight"]].to_string(index=False,
          formatters={"price": "{:,.2f}".format, "weight": "{:.1%}".format}))

    # Plotting (matplotlib needed). Saved to a file here instead of opening a window.
    try:
        import matplotlib
        matplotlib.use("Agg")                     # non-interactive backend
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 3))
        prices["close"].plot(ax=ax, label="close")
        prices["sma20"].plot(ax=ax, label="SMA20")
        ax.legend()
        ax.set_title("Close and 20-day SMA")
        with tempfile.TemporaryDirectory() as tmp:
            fig.savefig(Path(tmp) / "chart.png", dpi=80)
        plt.close(fig)
        show("matplotlib chart saved", True)
    except ImportError:
        show("matplotlib", "not installed (pip install matplotlib)")


# ============================================================================
# s26  FINANCIAL ANALYSIS: returns, risk, indicators
# ============================================================================

TRADING_DAYS = 252      # conventional number of trading days per year


# ---- Reusable analysis functions (pandas Series in, numbers/Series out) ------

def simple_returns(prices):
    # Percentage change from one period to the next.
    return prices.pct_change().dropna()


def log_returns(prices):
    # Log returns add across time, which makes multi-period math easy.
    return np.log(prices).diff().dropna()


def cumulative_return(returns):
    # Growth of $1 minus 1, from simple returns.
    return (1 + returns).cumprod() - 1


def annualized_return(returns, periods=TRADING_DAYS):
    # Geometric (compounded) annual return from periodic returns.
    growth = (1 + returns).prod()
    years = len(returns) / periods
    return growth ** (1 / years) - 1


def annualized_vol(returns, periods=TRADING_DAYS):
    # Volatility scales with the square root of time.
    return returns.std() * np.sqrt(periods)


def sharpe_ratio(returns, risk_free=0.0, periods=TRADING_DAYS):
    # Excess return per unit of total risk. risk_free is an ANNUAL rate.
    excess = returns - risk_free / periods
    return np.sqrt(periods) * excess.mean() / excess.std()


def sortino_ratio(returns, risk_free=0.0, periods=TRADING_DAYS):
    # Like Sharpe but only penalizes downside deviation.
    excess = returns - risk_free / periods
    downside = excess[excess < 0].std()
    return np.sqrt(periods) * excess.mean() / downside


def max_drawdown(prices):
    # Largest peak-to-trough decline, as a negative fraction.
    running_peak = prices.cummax()
    return (prices / running_peak - 1).min()


def calmar_ratio(prices, periods=TRADING_DAYS):
    r = simple_returns(prices)
    return annualized_return(r, periods) / abs(max_drawdown(prices))


def beta(asset_returns, market_returns):
    # Sensitivity of an asset to the market: cov(asset, market) / var(market).
    aligned = pd.concat([asset_returns, market_returns], axis=1).dropna()
    cov = aligned.cov().iloc[0, 1]
    return cov / aligned.iloc[:, 1].var()


def value_at_risk(returns, level=0.95):
    # Historical VaR: the loss not exceeded on `level` of days.
    return -np.percentile(returns.dropna(), (1 - level) * 100)


def expected_shortfall(returns, level=0.95):
    # Average loss on the days worse than VaR (CVaR).
    cutoff = np.percentile(returns.dropna(), (1 - level) * 100)
    return -returns[returns <= cutoff].mean()


# ---- Technical indicators ----------------------------------------------------

def sma(prices, window):
    # Simple moving average.
    return prices.rolling(window).mean()


def ema(prices, span):
    # Exponential moving average.
    return prices.ewm(span=span, adjust=False).mean()


def rsi(prices, window=14):
    # Relative Strength Index using Wilder's smoothing.
    delta = prices.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    avg_loss = loss.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    rs = avg_gain / avg_loss
    return 100 - 100 / (1 + rs)


def macd(prices, fast=12, slow=26, signal=9):
    # MACD line, signal line, and histogram.
    line = ema(prices, fast) - ema(prices, slow)
    sig = ema(line, signal)
    return pd.DataFrame({"macd": line, "signal": sig, "hist": line - sig})


def bollinger(prices, window=20, num_std=2):
    # Bollinger bands: moving average +/- k standard deviations.
    mid = prices.rolling(window).mean()
    std = prices.rolling(window).std()
    return pd.DataFrame({"mid": mid, "upper": mid + num_std * std, "lower": mid - num_std * std})


def atr(df, window=14):
    # Average True Range from high/low/close columns.
    prev_close = df["close"].shift(1)
    tr = pd.concat([
        df["high"] - df["low"],
        (df["high"] - prev_close).abs(),
        (df["low"] - prev_close).abs(),
    ], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()


def vwap(df):
    # Cumulative volume-weighted average price (typical price weighted by volume).
    typical = (df["high"] + df["low"] + df["close"]) / 3
    return (typical * df["volume"]).cumsum() / df["volume"].cumsum()


# ---- Portfolio math ----------------------------------------------------------

def portfolio_stats(weights, mean_returns, cov_matrix, periods=TRADING_DAYS):
    # Annualized return and volatility for a weight vector.
    weights = np.asarray(weights)
    ret = float(weights @ mean_returns) * periods
    vol = float(np.sqrt(weights @ cov_matrix @ weights) * np.sqrt(periods))
    return ret, vol


def backtest_sma_crossover(prices, fast=10, slow=30):
    # Long when fast SMA > slow SMA, otherwise flat. Signal is lagged one day
    # (shift(1)) so we never trade on information we would not have had yet.
    fast_ma, slow_ma = sma(prices, fast), sma(prices, slow)
    position = (fast_ma > slow_ma).astype(int).shift(1).fillna(0)
    daily = prices.pct_change().fillna(0)
    strategy = position * daily
    return pd.DataFrame({
        "buy_hold": (1 + daily).cumprod(),
        "strategy": (1 + strategy).cumprod(),
        "position": position,
    })


def s26_financial_analysis():
    banner("s26  Financial analysis: returns, risk, indicators")
    if not (HAVE_PANDAS and HAVE_NUMPY):
        print("pandas/numpy not installed (pip install pandas numpy); skipping.")
        return

    # Synthetic data keeps this section offline. For real data see fetch_prices()
    # at the bottom of this section.
    df = make_price_frame(n=300, seed=3)
    market = make_price_frame(n=300, seed=7)["close"]
    px = df["close"]

    # Returns.
    r = simple_returns(px)
    lr = log_returns(px)
    show("mean daily return", round(r.mean(), 5))
    show("sum log returns == log growth", np.isclose(lr.sum(), np.log(px.iloc[-1] / px.iloc[0])))
    show("cumulative return", round(cumulative_return(r).iloc[-1], 4))

    # Risk and performance statistics.
    show("annualized return", round(annualized_return(r), 4))
    show("annualized volatility", round(annualized_vol(r), 4))
    show("Sharpe (rf=2%)", round(sharpe_ratio(r, 0.02), 3))
    show("Sortino (rf=2%)", round(sortino_ratio(r, 0.02), 3))
    show("max drawdown", round(max_drawdown(px), 4))
    show("Calmar", round(calmar_ratio(px), 3))
    show("beta vs market", round(beta(r, simple_returns(market)), 3))
    show("95% VaR (1 day)", round(value_at_risk(r, 0.95), 4))
    show("95% expected shortfall", round(expected_shortfall(r, 0.95), 4))

    # Distribution shape: skew and kurtosis matter more than people expect.
    show("skew / excess kurtosis", (round(r.skew(), 3), round(r.kurt(), 3)))

    # Parametric VaR assumes normal returns (usually understates tail risk).
    z95 = 1.6449
    show("parametric 95% VaR", round(z95 * r.std() - r.mean(), 4))

    # Indicators.
    ind = pd.DataFrame({
        "close": px,
        "sma20": sma(px, 20),
        "ema12": ema(px, 12),
        "rsi14": rsi(px, 14),
    })
    show("last RSI", round(ind["rsi14"].iloc[-1], 2))
    show("RSI within 0..100", ind["rsi14"].dropna().between(0, 100).all())
    m = macd(px)
    show("MACD hist columns", list(m.columns))
    bb = bollinger(px)
    show("bands ordered", bool((bb["upper"].dropna() >= bb["lower"].dropna()).all()))
    show("ATR last", round(atr(df).iloc[-1], 3))
    show("VWAP last", round(vwap(df).iloc[-1], 2))

    # Simple strategy backtest.
    bt = backtest_sma_crossover(px, 10, 30)
    show("buy & hold final", round(bt["buy_hold"].iloc[-1], 3))
    show("strategy final", round(bt["strategy"].iloc[-1], 3))
    show("days in market", int(bt["position"].sum()))
    # Beware: no costs, no slippage, and parameters tuned on the same data overfit.

    # Rolling statistics.
    roll_vol = (r.rolling(30).std() * np.sqrt(TRADING_DAYS)).dropna()
    show("rolling vol range", (round(roll_vol.min(), 3), round(roll_vol.max(), 3)))
    roll_beta = r.rolling(60).cov(simple_returns(market)) / simple_returns(market).rolling(60).var()
    show("rolling beta last", round(roll_beta.iloc[-1], 3))

    # Multi-asset portfolio.
    symbols = ["AAPL", "MSFT", "XOM", "JPM"]
    wide = pd.concat(
        {s: make_price_frame(n=300, seed=i + 10)["close"] for i, s in enumerate(symbols)}, axis=1)
    rets = wide.pct_change().dropna()
    mean_r = rets.mean().values
    cov = rets.cov().values

    equal_w = np.repeat(1 / len(symbols), len(symbols))
    er, ev = portfolio_stats(equal_w, mean_r, cov)
    show("equal-weight ret / vol", (round(er, 4), round(ev, 4)))

    # Random portfolios approximate the efficient frontier.
    rng = np.random.default_rng(0)
    best = None
    for _ in range(2000):
        w = rng.random(len(symbols))
        w /= w.sum()
        pr, pv = portfolio_stats(w, mean_r, cov)
        sr = (pr - 0.02) / pv
        if best is None or sr > best[0]:
            best = (sr, w, pr, pv)
    show("best random Sharpe", round(best[0], 3))
    show("best weights", dict(zip(symbols, best[1].round(3))))

    # Minimum-variance portfolio analytically: w = C^-1 1 / (1' C^-1 1).
    inv = np.linalg.inv(cov)
    ones = np.ones(len(symbols))
    w_min = inv @ ones / (ones @ inv @ ones)
    show("min-variance weights", dict(zip(symbols, w_min.round(3))))

    # Correlation heat-map data (numbers only).
    show("correlations", rets.corr().round(2).iloc[0].to_dict())

    # Diversification: portfolio vol vs weighted average of individual vols.
    indiv_vol = rets.std().values * np.sqrt(TRADING_DAYS)
    show("avg individual vol vs portfolio", (round(float(equal_w @ indiv_vol), 4), round(ev, 4)))

    # Monte Carlo: simulate future price paths with geometric Brownian motion.
    mu, sigma = r.mean(), r.std()
    days, paths = 60, 2000
    shocks = rng.normal(mu, sigma, size=(days, paths))
    sim = px.iloc[-1] * np.cumprod(1 + shocks, axis=0)
    final = sim[-1]
    show("MC 5th / 50th / 95th pct", tuple(np.percentile(final, [5, 50, 95]).round(2)))
    show("MC probability of loss", round(float((final < px.iloc[-1]).mean()), 3))

    # Position sizing by fixed fractional risk.
    account, risk_pct, entry, stop = 100_000, 0.01, 100.0, 95.0
    shares = int((account * risk_pct) / (entry - stop))
    show("shares to risk 1%", shares)

    # Calendar effects: average return by weekday and month.
    by_weekday = r.groupby(r.index.dayofweek).mean().round(5)
    show("mean return by weekday", by_weekday.to_dict())

    # Align two time series safely before comparing them.
    a, b = px, market.iloc[10:]
    aligned = pd.concat([a, b], axis=1, join="inner", keys=["a", "b"])
    show("aligned rows", len(aligned))

    # Normalize prices to 100 for comparing different-priced assets.
    rebased = wide / wide.iloc[0] * 100
    show("rebased start values", rebased.iloc[0].round(1).tolist())

    # Winsorize / clip outliers before computing statistics.
    clipped = r.clip(lower=r.quantile(0.01), upper=r.quantile(0.99))
    show("clipped std <= raw std", clipped.std() <= r.std())

    # Z-score for mean-reversion signals.
    z = (px - px.rolling(20).mean()) / px.rolling(20).std()
    show("last z-score", round(z.iloc[-1], 3))

    # Linear regression of asset vs market returns (alpha / beta) with numpy.
    pair = pd.concat([r, simple_returns(market)], axis=1).dropna()
    b1, a1 = np.polyfit(pair.iloc[:, 1], pair.iloc[:, 0], 1)
    show("alpha (daily) / beta", (round(a1, 5), round(b1, 3)))


def fetch_prices(ticker, start, end):
    # Real market data with yfinance (pip install yfinance). Not run by default
    # because it needs internet. Check the data provider's terms of use.
    import yfinance as yf
    data = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    data.columns = [c[0].lower() if isinstance(c, tuple) else c.lower() for c in data.columns]
    return data


# ============================================================================
# s27  FINANCIAL MATH: time value of money, Decimal money handling
# ============================================================================

def future_value(pv, rate, periods):
    # FV = PV * (1 + r)^n
    return pv * (1 + rate) ** periods


def present_value(fv, rate, periods):
    # PV = FV / (1 + r)^n
    return fv / (1 + rate) ** periods


def annuity_fv(payment, rate, periods):
    # Future value of equal end-of-period payments.
    if rate == 0:
        return payment * periods
    return payment * (((1 + rate) ** periods - 1) / rate)


def annuity_pv(payment, rate, periods):
    # Present value of equal end-of-period payments.
    if rate == 0:
        return payment * periods
    return payment * (1 - (1 + rate) ** -periods) / rate


def loan_payment(principal, annual_rate, years, payments_per_year=12):
    # Fixed payment for a fully amortizing loan.
    r = annual_rate / payments_per_year
    n = years * payments_per_year
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def npv(rate, cashflows):
    # cashflows[0] occurs now (t=0); later flows are discounted.
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(cashflows))


def irr(cashflows, lo=-0.99, hi=10.0, tol=1e-10, max_iter=200):
    # Internal rate of return via bisection (no external libraries needed).
    f_lo, f_hi = npv(lo, cashflows), npv(hi, cashflows)
    if f_lo * f_hi > 0:
        raise ValueError("IRR not bracketed: cash flows may lack a sign change")
    for _ in range(max_iter):
        mid = (lo + hi) / 2
        f_mid = npv(mid, cashflows)
        if abs(f_mid) < tol:
            return mid
        if f_lo * f_mid < 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def cagr(start_value, end_value, years):
    # Compound annual growth rate.
    return (end_value / start_value) ** (1 / years) - 1


def effective_annual_rate(nominal, compounds_per_year):
    return (1 + nominal / compounds_per_year) ** compounds_per_year - 1


def bond_price(face, coupon_rate, ytm, years, freq=2):
    # Price a plain-vanilla bond from its yield to maturity.
    n = years * freq
    c = face * coupon_rate / freq
    y = ytm / freq
    return sum(c / (1 + y) ** t for t in range(1, n + 1)) + face / (1 + y) ** n


def bond_ytm(price, face, coupon_rate, years, freq=2):
    # Solve for yield by bisection.
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if bond_price(face, coupon_rate, mid, years, freq) > price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def norm_cdf(x):
    # Standard normal CDF using math.erf (no scipy required).
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def black_scholes(spot, strike, years, rate, vol, kind="call"):
    # European option price with no dividends.
    d1 = (math.log(spot / strike) + (rate + 0.5 * vol ** 2) * years) / (vol * math.sqrt(years))
    d2 = d1 - vol * math.sqrt(years)
    if kind == "call":
        return spot * norm_cdf(d1) - strike * math.exp(-rate * years) * norm_cdf(d2)
    return strike * math.exp(-rate * years) * norm_cdf(-d2) - spot * norm_cdf(-d1)


def kelly_fraction(win_prob, win_loss_ratio):
    # Kelly criterion: fraction of capital to wager. Usually scaled down in practice.
    return win_prob - (1 - win_prob) / win_loss_ratio


def amortization_schedule(principal, annual_rate, years):
    # Exact-to-the-cent schedule using Decimal.
    principal = Decimal(str(principal))
    monthly = Decimal(str(annual_rate)) / 12
    n = years * 12
    pmt = (principal * monthly / (1 - (1 + monthly) ** -n)).quantize(Decimal("0.01"), ROUND_HALF_UP)
    balance, rows = principal, []
    for month in range(1, n + 1):
        interest = (balance * monthly).quantize(Decimal("0.01"), ROUND_HALF_UP)
        pay = pmt if month < n else balance + interest      # final payment clears the balance
        principal_part = pay - interest
        balance -= principal_part
        rows.append((month, pay, interest, principal_part, balance))
    return rows


def allocate_cents(total, weights):
    # Split a Decimal amount by weights so the parts sum EXACTLY to the total.
    total = Decimal(total)
    raw = [total * Decimal(str(w)) for w in weights]
    floored = [r.quantize(Decimal("0.01"), rounding="ROUND_DOWN") for r in raw]
    leftover = int((total - sum(floored)) * 100)
    order = sorted(range(len(raw)), key=lambda i: raw[i] - floored[i], reverse=True)
    for i in order[:leftover]:
        floored[i] += Decimal("0.01")
    return floored


def s27_financial_math():
    banner("s27  Financial math: time value of money, Decimal money")

    # Compound growth.
    show("FV of $10,000 @7% for 20y", round(future_value(10_000, 0.07, 20), 2))
    show("PV of $50,000 in 10y @5%", round(present_value(50_000, 0.05, 10), 2))
    show("rule of 72 (years to double @8%)", round(72 / 8, 1))
    show("exact years to double @8%", round(math.log(2) / math.log(1.08), 2))

    # Recurring contributions.
    show("save $500/mo @6%/yr 30y", round(annuity_fv(500, 0.06 / 12, 360), 2))
    show("PV of $1,000/yr x 10 @5%", round(annuity_pv(1000, 0.05, 10), 2))

    # Loans.
    pmt = loan_payment(300_000, 0.065, 30)
    show("30y $300k @6.5% payment", round(pmt, 2))
    show("total interest", round(pmt * 360 - 300_000, 2))

    # Effective rates and growth.
    show("EAR 12% monthly", round(effective_annual_rate(0.12, 12), 5))
    show("CAGR 10k -> 25k in 8y", round(cagr(10_000, 25_000, 8), 4))

    # NPV and IRR for a project: negative first flow, positive later.
    flows = [-1000, 300, 400, 500, 200]
    show("NPV @10%", round(npv(0.10, flows), 2))
    show("IRR", round(irr(flows), 4))

    # Bonds.
    price = bond_price(1000, 0.05, 0.06, 10)
    show("bond price (5% coupon, 6% ytm)", round(price, 2))
    show("recovered YTM", round(bond_ytm(price, 1000, 0.05, 10), 5))

    # Option pricing.
    call = black_scholes(100, 100, 1, 0.05, 0.2, "call")
    put = black_scholes(100, 100, 1, 0.05, 0.2, "put")
    show("BS call / put", (round(call, 4), round(put, 4)))
    parity = call - put - (100 - 100 * math.exp(-0.05))
    show("put-call parity error", round(parity, 10))

    # Position sizing.
    show("Kelly (55% win, 1:1)", round(kelly_fraction(0.55, 1.0), 3))

    # numpy_financial provides npv/irr/pmt too (pip install numpy-financial).
    try:
        import numpy_financial as npf
        show("npf.irr", round(float(npf.irr(flows)), 4))
        show("npf.pmt", round(float(npf.pmt(0.065 / 12, 360, -300_000)), 2))
    except ImportError:
        show("numpy_financial", "not installed (optional)")

    # ---- Decimal for money ------------------------------------------------

    # Floats accumulate binary rounding errors; Decimal does not.
    float_total = sum([0.1] * 10)
    dec_total = sum([Decimal("0.1")] * 10)
    show("float sum of ten 0.1", float_total)
    show("Decimal sum", dec_total)

    # Always construct Decimals from strings (or ints), never from floats.
    show("Decimal('19.99') * 3", Decimal("19.99") * 3)

    # Rounding to cents.
    cents = Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    show("2.675 -> cents", cents)

    # Sales tax and totals.
    subtotal = Decimal("149.97")
    tax = (subtotal * Decimal("0.0825")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    show("tax / total", (tax, subtotal + tax))

    # Allocate an amount so parts sum exactly.
    parts = allocate_cents("100.00", [1 / 3, 1 / 3, 1 / 3])
    show("split $100 three ways", parts)
    show("parts sum", sum(parts))

    # Amortization schedule with exact cents.
    sched = amortization_schedule(10_000, 0.06, 1)
    show("12-month payment", sched[0][1])
    show("final balance", sched[-1][4])
    show("total interest", sum(row[2] for row in sched))
    month, pay, interest, principal_part, balance = sched[0]
    show("month 1 split", (interest, principal_part, balance))

    # Formatting currency.
    amount = Decimal("1234567.891")
    show("currency", f"${amount:,.2f}")
    show("negative in parens", f"({abs(Decimal('-45.5')):,.2f})")
    show("percent", f"{Decimal('0.0725'):.2%}")

    # Convert between units safely.
    show("basis points", Decimal("0.0025") * 10_000)
    show("bps to percent", Decimal("25") / 10_000)

    # Compare Decimals with a tolerance instead of exact == when mixing sources.
    a, b = Decimal("0.30"), Decimal("0.1") + Decimal("0.2")
    show("exact equal", a == b)

    # Inflation adjustment and real returns.
    nominal, inflation = 0.08, 0.03
    real = (1 + nominal) / (1 + inflation) - 1
    show("real return", round(real, 4))
    show("$1000 purchasing power in 20y @3%", round(1000 / (1.03) ** 20, 2))

    # Dollar-cost averaging vs lump sum on a price path.
    prices = [10, 8, 9, 12, 11, 13]
    invest = 600
    dca_shares = sum((invest / len(prices)) / p for p in prices)
    lump_shares = invest / prices[0]
    show("DCA vs lump shares", (round(dca_shares, 2), round(lump_shares, 2)))
    show("DCA vs lump final value", (round(dca_shares * prices[-1], 2), round(lump_shares * prices[-1], 2)))

    # Break-even and margin of safety helpers.
    fixed, price_unit, var_cost = 10_000, 25, 15
    show("break-even units", math.ceil(fixed / (price_unit - var_cost)))

    # Moving average with only the standard library.
    closes = [10, 11, 12, 13, 12, 14, 15, 16]
    window = 3
    sma_list = [round(sum(closes[i - window + 1: i + 1]) / window, 3) for i in range(window - 1, len(closes))]
    show("pure-Python SMA", sma_list)

    # Max drawdown with the standard library.
    peak, worst = closes[0], 0.0
    for c in closes:
        peak = max(peak, c)
        worst = min(worst, c / peak - 1)
    show("pure-Python max drawdown", round(worst, 4))

    # Returns from a list.
    rets = [closes[i] / closes[i - 1] - 1 for i in range(1, len(closes))]
    show("mean / stdev returns", (round(statistics.mean(rets), 4), round(statistics.stdev(rets), 4)))
    show("annualized Sharpe-ish", round(statistics.mean(rets) / statistics.stdev(rets) * math.sqrt(252), 2))


# ============================================================================
# s28  DATA PIPELINES: putting it all together (runnable offline)
# ============================================================================

# A small extract -> clean -> load -> query -> analyze pipeline, using a fake
# "API" payload, sqlite (swap for MySQL), and pandas when available.

def extract_fake_payload():
    # Pretend this came from session.get(url).json(). Contains typical mess:
    # strings for numbers, missing values, duplicates, mixed date formats.
    return [
        {"ticker": "aapl ", "date": "2024-01-02", "close": "185.64", "volume": "82488700"},
        {"ticker": "AAPL",  "date": "2024-01-03", "close": "184.25", "volume": "58414500"},
        {"ticker": "AAPL",  "date": "2024-01-03", "close": "184.25", "volume": "58414500"},  # duplicate
        {"ticker": "AAPL",  "date": "01/04/2024", "close": "181.91", "volume": "71983600"},  # other format
        {"ticker": "MSFT",  "date": "2024-01-02", "close": "370.87", "volume": "25258600"},
        {"ticker": "MSFT",  "date": "2024-01-03", "close": "",       "volume": "23083500"},  # missing close
        {"ticker": "MSFT",  "date": "2024-01-04", "close": "367.94", "volume": "20901500"},
        {"ticker": "XOM",   "date": "2024-01-02", "close": "102.31", "volume": "n/a"},       # bad volume
    ]


def clean_record(raw):
    # Validate and convert one record; return None if it is unusable.
    ticker = raw["ticker"].strip().upper()
    if not ticker:
        return None

    parsed_date = None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            parsed_date = datetime.strptime(raw["date"], fmt).date()
            break
        except ValueError:
            continue
    if parsed_date is None:
        return None

    try:
        close = Decimal(raw["close"])
    except Exception:
        return None                       # missing/invalid close: drop the row

    try:
        volume = int(raw["volume"])
    except (ValueError, TypeError):
        volume = None                     # optional field: keep the row, store NULL

    return {"ticker": ticker, "trade_date": parsed_date.isoformat(), "close": str(close), "volume": volume}


def clean_all(raw_rows):
    # Clean, then dedupe on (ticker, date) keeping the last occurrence.
    cleaned = (clean_record(r) for r in raw_rows)
    unique = {}
    for rec in cleaned:
        if rec is not None:
            unique[(rec["ticker"], rec["trade_date"])] = rec
    return list(unique.values())


def load_to_db(conn, rows):
    # Create the table if needed and upsert rows in one transaction.
    conn.execute("""
        CREATE TABLE IF NOT EXISTS daily_prices (
            ticker TEXT NOT NULL, trade_date TEXT NOT NULL,
            close TEXT NOT NULL, volume INTEGER,
            PRIMARY KEY (ticker, trade_date)
        )
    """)
    with conn:
        conn.executemany("""
            INSERT INTO daily_prices (ticker, trade_date, close, volume)
            VALUES (:ticker, :trade_date, :close, :volume)
            ON CONFLICT (ticker, trade_date) DO UPDATE SET
                close = excluded.close, volume = excluded.volume
        """, rows)


def s28_pipeline():
    banner("s28  Data pipeline: extract -> clean -> load -> query -> analyze")

    raw = extract_fake_payload()
    show("raw rows", len(raw))

    cleaned = clean_all(raw)
    show("clean rows", len(cleaned))
    show("dropped", len(raw) - len(cleaned))
    show("sample", cleaned[0])

    conn = sqlite3.connect(":memory:")
    load_to_db(conn, cleaned)
    load_to_db(conn, cleaned)             # running twice does not duplicate rows (idempotent)
    show("rows in db", conn.execute("SELECT COUNT(*) FROM daily_prices").fetchone()[0])

    # Query: latest close per ticker.
    latest = conn.execute("""
        SELECT ticker, MAX(trade_date), close FROM daily_prices GROUP BY ticker ORDER BY ticker
    """).fetchall()
    show("latest per ticker", latest)

    # Analyze with the standard library when pandas is missing...
    by_ticker = defaultdict(list)
    for ticker, d, close, volume in conn.execute(
            "SELECT ticker, trade_date, close, volume FROM daily_prices ORDER BY ticker, trade_date"):
        by_ticker[ticker].append((d, Decimal(close)))
    for ticker, series in by_ticker.items():
        if len(series) >= 2:
            change = series[-1][1] / series[0][1] - 1
            show(f"{ticker} change", f"{change:.2%}")

    # ...or with pandas when it is installed.
    if HAVE_PANDAS:
        df = pd.read_sql_query("SELECT * FROM daily_prices", conn, parse_dates=["trade_date"])
        df["close"] = df["close"].astype(float)
        summary = df.groupby("ticker").agg(
            days=("close", "size"), first=("close", "first"), last=("close", "last"))
        summary["change"] = (summary["last"] / summary["first"] - 1).round(4)
        print(summary)

    conn.close()

    # The same pipeline against MySQL differs in only a few places:
    #   * connection:       mysql.connector.connect(...) / SQLAlchemy engine
    #   * placeholders:     %s or %(name)s instead of ? or :name
    #   * upsert syntax:    ON DUPLICATE KEY UPDATE close = VALUES(close)
    #   * column types:     DATE, DECIMAL(14,4), BIGINT instead of TEXT/INTEGER
    show("pipeline note", "structure stays the same; swap the load step")


# ============================================================================
# s29  EVERYDAY RECIPES
# ============================================================================

def s29_recipes():
    banner("s29  Everyday recipes")

    # Count word frequency in text.
    text = "the cat and the hat and the bat"
    freq = Counter(text.split())
    show("top words", freq.most_common(2))

    # Flatten nested dicts into dotted keys.
    def flatten(d, parent=""):
        out = {}
        for k, v in d.items():
            key = f"{parent}.{k}" if parent else k
            if isinstance(v, dict):
                out.update(flatten(v, key))
            else:
                out[key] = v
        return out

    show("flatten dict", flatten({"a": {"b": 1, "c": {"d": 2}}, "e": 3}))

    # Safe nested get with a path.
    def dig(data, *path, default=None):
        for key in path:
            try:
                data = data[key]
            except (KeyError, IndexError, TypeError):
                return default
        return data

    show("dig", dig({"a": [{"b": 5}]}, "a", 0, "b"))
    show("dig missing", dig({"a": 1}, "x", "y", default="n/a"))

    # Group by with itertools after sorting; or defaultdict(list).
    rows = [("b", 1), ("a", 2), ("b", 3)]
    grouped = defaultdict(list)
    for k, v in rows:
        grouped[k].append(v)
    show("grouped", dict(grouped))

    # Chunk a list into batches.
    items = list(range(10))
    show("batches", [items[i:i + 4] for i in range(0, len(items), 4)])

    # Retry helper with exponential backoff and jitter.
    def retry_call(func, attempts=4, base_delay=0.01, exceptions=(Exception,)):
        for attempt in range(1, attempts + 1):
            try:
                return func()
            except exceptions:
                if attempt == attempts:
                    raise
                time.sleep(base_delay * 2 ** (attempt - 1) * random.uniform(0.5, 1.5))

    calls = {"n": 0}

    def sometimes():
        calls["n"] += 1
        if calls["n"] < 3:
            raise IOError("temporary")
        return "worked"

    show("retry_call", retry_call(sometimes, exceptions=(IOError,)))

    # Memoize a function with a dict (when lru_cache is not suitable).
    memo = {}

    def slow_square(n):
        if n not in memo:
            memo[n] = n * n
        return memo[n]

    show("memo", (slow_square(9), len(memo)))

    # Progress display without extra libraries.
    for i in range(1, 4):
        sys.stdout.write(f"\r  progress {i}/3")
        sys.stdout.flush()
    print()

    # Simple timer decorator pattern, config merge pattern, and dedupe pattern.
    defaults = {"retries": 3, "timeout": 10}
    user = {"timeout": 30}
    show("config merge", {**defaults, **user})

    # Sort mixed None values safely.
    values = [3, None, 1, 2, None]
    show("sort with None last", sorted(values, key=lambda v: (v is None, v if v is not None else 0)))

    # Find the most common element and index of the max.
    data = [4, 8, 8, 2, 9, 8]
    show("mode", Counter(data).most_common(1)[0][0])
    show("index of max", data.index(max(data)))

    # Zip two lists into a dict, and invert a dict of lists.
    show("zip to dict", dict(zip("abc", range(3))))
    show("invert dict of lists", {v: k for k, vs in {"x": [1, 2], "y": [3]}.items() for v in vs})

    # String to bool.
    def to_bool(text):
        return str(text).strip().lower() in {"1", "true", "yes", "y", "on"}

    show("to_bool", [to_bool(x) for x in ["True", "no", "1", "ON"]])

    # Human-readable sizes and durations.
    def human_bytes(n):
        for unit in ["B", "KB", "MB", "GB", "TB"]:
            if n < 1024 or unit == "TB":
                return f"{n:.1f} {unit}"
            n /= 1024

    def human_duration(seconds):
        parts = []
        for name, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
            qty, seconds = divmod(int(seconds), size)
            if qty:
                parts.append(f"{qty}{name}")
        return " ".join(parts) or "0s"

    show("human_bytes", human_bytes(5_368_709_120))
    show("human_duration", human_duration(93784))

    # Hashing for change detection / cache keys (md5/sha256 from hashlib).
    import hashlib
    show("sha256 prefix", hashlib.sha256(b"hello").hexdigest()[:16])
    show("row fingerprint", hashlib.md5(json.dumps({"a": 1}, sort_keys=True).encode()).hexdigest()[:8])

    # UUIDs for unique ids and base64 for encoding binary as text.
    import uuid
    import base64
    show("uuid4 length", len(str(uuid.uuid4())))
    show("base64", base64.b64encode(b"hello").decode())

    # Copy to clipboard / open file in default app are OS-specific; skip.

    # Run a shell command and capture its output.
    import subprocess
    result = subprocess.run([sys.executable, "-c", "print(2 + 2)"], capture_output=True, text=True)
    show("subprocess stdout", result.stdout.strip())
    show("returncode", result.returncode)

    # Scheduling a recurring job: simplest loop (use cron / Task Scheduler / APScheduler for real use).
    #   while True:
    #       run_job()
    #       time.sleep(3600)

    # Simple CLI menu pattern (not executed): while True: choice = input(...).
    # Dataclass -> JSON and back.
    @dataclass
    class Quote:
        symbol: str
        price: float

    payload = json.dumps(asdict(Quote("AAPL", 190.5)))
    show("dataclass to json", payload)
    show("json to dataclass", Quote(**json.loads(payload)))

    # Pretty tables in the terminal without libraries.
    table = [("AAPL", 190.5, 0.012), ("MSFT", 410.25, -0.004)]
    print(f"  {'Symbol':<8}{'Price':>10}{'Change':>9}")
    for sym, px, chg in table:
        print(f"  {sym:<8}{px:>10,.2f}{chg:>9.1%}")

    # Date-partitioned file names.
    show("dated filename", f"prices_{date(2024, 3, 15):%Y%m%d}.csv")

    # Enumerate with a stop condition, and stop early with any().
    show("any early exit", any(x > 3 for x in [1, 2, 4, 5]))

    # Read a text file backwards, last N lines (tail).
    lines = [f"line {i}" for i in range(100)]
    show("tail 3", lines[-3:])
    show("deque tail", list(deque(lines, maxlen=2)))


# ============================================================================
# MAIN: section registry and command-line runner
# ============================================================================

SECTIONS = {
    "s01": s01_basics,
    "s02": s02_numbers,
    "s03": s03_strings,
    "s04": s04_lists,
    "s05": s05_tuples,
    "s06": s06_sets,
    "s07": s07_dicts,
    "s08": s08_control_flow,
    "s09": s09_comprehensions_generators,
    "s10": s10_functions,
    "s11": s11_classes,
    "s12": s12_exceptions,
    "s13": s13_files,
    "s14": s14_dates,
    "s15": s15_regex,
    "s16": s16_itertools,
    "s17": s17_context_iter_typing,
    "s18": s18_concurrency,
    "s19": s19_tooling,
    "s20": s20_requests_session,
    "s21": s21_scraping,
    "s22": s22_sql_sqlite,
    "s23": s23_mysql_notes,
    "s24": s24_numpy,
    "s25": s25_pandas,
    "s26": s26_financial_analysis,
    "s27": s27_financial_math,
    "s28": s28_pipeline,
    "s29": s29_recipes,
}


def main(argv=None):
    # Parse which sections to run; default is all of them.
    parser = argparse.ArgumentParser(description="Runnable Python cheat sheet")
    parser.add_argument("sections", nargs="*", help="section ids like s05 s22 (default: all)")
    parser.add_argument("--list", action="store_true", help="list sections and exit")
    args = parser.parse_args(argv)

    if args.list:
        for key, func in SECTIONS.items():
            print(f"{key}  {func.__name__}")
        return 0

    chosen = args.sections or list(SECTIONS)
    unknown = [c for c in chosen if c not in SECTIONS]
    if unknown:
        print(f"unknown sections: {unknown}. Use --list to see valid ids.")
        return 2

    for key in chosen:
        SECTIONS[key]()
    print("\nDone.")
    return 0


# The __main__ guard keeps imports from running the program and is required
# for multiprocessing on Windows/macOS.
if __name__ == "__main__":
    sys.exit(main())
