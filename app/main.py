from q7kit import init_one
from q7kit.alpha import alpha_one
from q7kit.beta import Payload
from q7kit.beta import beta_unique
from q7kit.beta import shared_name
from q7kit.delta import delta_one
from q7kit.http import http_one

from app.model import helper_one


def call_alpha(s):
    return alpha_one(s)


def call_beta_unique(s):
    return beta_unique(s)


def call_delta(s):
    return delta_one(s)


def call_http(s):
    return http_one(s)


def call_shared(s):
    return shared_name(s)


def call_payload(s):
    return Payload(s)


def call_init(s):
    return init_one(s)


def local_call(s):
    return helper_one(s)


def local_plain(s):
    return local_call(s)
