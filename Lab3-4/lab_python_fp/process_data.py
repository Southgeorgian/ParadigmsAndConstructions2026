import json
import re
import sys
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique

JOB = "job-name"
PROGRAMMER = re.compile(r"программист\b", re.IGNORECASE)


@print_result
def f1(arg):
    return sorted(Unique(field(arg, JOB), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(PROGRAMMER.match, arg))


@print_result
def f3(arg):
    return list(map(lambda job: job + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100_000, 200_000)
    pairs = zip(arg, salaries)
    return [f"{job}, зарплата {pay} руб." for job, pay in pairs]


if __name__ == "__main__":
    path = Path(__file__).with_name("data_light.json")
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])

    with path.open(encoding="utf-8-sig") as file:
        data = json.load(file)

    with cm_timer_1():
        f4(f3(f2(f1(data))))
