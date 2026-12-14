"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_ansible_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "ansible")
        self.assertTrue(values, "Missing ansible tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("7.0.0"))

    def test_setuptools_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "setuptools")
        self.assertTrue(values, "Missing setuptools tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("65.5.1"))

    def test_wheel_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "wheel")
        self.assertTrue(values, "Missing wheel tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.38.1"))

    def test_certifi_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "certifi")
        self.assertTrue(values, "Missing certifi tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2022.12.7"))

    def test_pillow_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "pillow")
        self.assertTrue(values, "Missing pillow tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("9.3.0"))

    def test_twisted_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "twisted")
        self.assertTrue(values, "Missing twisted tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("22.10.0"))

    def test_protobuf_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "protobuf")
        self.assertTrue(values, "Missing protobuf tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.20.3"))

    def test_mako_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "mako")
        self.assertTrue(values, "Missing mako tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.2.2"))

    def test_lxml_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "lxml")
        self.assertTrue(values, "Missing lxml tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.9.4"))

    def test_ujson_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "ujson")
        self.assertTrue(values, "Missing ujson tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.0"))

    def test_numpy_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "numpy")
        self.assertTrue(values, "Missing numpy tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.22.0"))

    def test_bottle_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "bottle")
        self.assertTrue(values, "Missing bottle tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.12.25"))

    def test_pyjwt_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "pyjwt")
        self.assertTrue(values, "Missing pyjwt tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.4.0"))

    def test_paramiko_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "paramiko")
        self.assertTrue(values, "Missing paramiko tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.12.0"))

    def test_waitress_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "waitress")
        self.assertTrue(values, "Missing waitress tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.1.1"))

    def test_ipython_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "ipython")
        self.assertTrue(values, "Missing ipython tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("7.16.3"))

    def test_celery_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "celery")
        self.assertTrue(values, "Missing celery tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.2.7"))

    def test_pip_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "pip")
        self.assertTrue(values, "Missing pip tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("21.1"))

    def test_babel_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "babel")
        self.assertTrue(values, "Missing babel tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.9.1"))

    def test_django_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "django")
        self.assertTrue(values, "Missing django tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.28"))

    def test_urllib3_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "urllib3")
        self.assertTrue(values, "Missing urllib3 tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.26.20"))

    def test_eventlet_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "eventlet")
        self.assertTrue(values, "Missing eventlet tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.31.0"))

    def test_rsa_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "rsa")
        self.assertTrue(values, "Missing rsa tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.7"))

    def test_py_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "py")
        self.assertTrue(values, "Missing py tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.10.0"))

    def test_django_debug_toolbar_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "django-debug-toolbar")
        self.assertTrue(values, "Missing django-debug-toolbar tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.1"))

    def test_pygments_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "pygments")
        self.assertTrue(values, "Missing pygments tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.7.4"))

    def test_pyyaml_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.1"))

    def test_jinja2_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "jinja2")
        self.assertTrue(values, "Missing jinja2 tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.3"))

    def test_djangorestframework_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "djangorestframework")
        self.assertTrue(values, "Missing djangorestframework tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.11.2"))

    def test_httplib2_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "httplib2")
        self.assertTrue(values, "Missing httplib2 tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.19.0"))

    def test_cryptography_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "cryptography")
        self.assertTrue(values, "Missing cryptography tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.4.8"))

    def test_markupsafe_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "MarkupSafe")
        self.assertTrue(values, "Missing MarkupSafe tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))

    def test_requests_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "requests")
        self.assertTrue(values, "Missing requests tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.27.1"))

    def test_billiard_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "billiard")
        self.assertTrue(values, "Missing billiard tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.6.4.0"))

    def test_kombu_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "kombu")
        self.assertTrue(values, "Missing kombu tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.2.4"))

    def test_amqp_tests_python3_libraries_req_txt(self):
        values = pins("tests/python3-libraries/requirements.txt", "amqp")
        self.assertTrue(values, "Missing amqp tests/python3-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.1.1"))

    def test_graphite_web_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "graphite-web")
        self.assertTrue(values, "Missing graphite-web tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.10"))

    def test_lxml_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "lxml")
        self.assertTrue(values, "Missing lxml tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.9.4"))

    def test_bottle_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "bottle")
        self.assertTrue(values, "Missing bottle tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.12.25"))

    def test_paramiko_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "paramiko")
        self.assertTrue(values, "Missing paramiko tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.12.0"))

    def test_babel_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "babel")
        self.assertTrue(values, "Missing babel tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.9.1"))

    def test_urllib3_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "urllib3")
        self.assertTrue(values, "Missing urllib3 tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.26.20"))

    def test_py_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "py")
        self.assertTrue(values, "Missing py tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.10.0"))

    def test_django_debug_toolbar_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "django-debug-toolbar")
        self.assertTrue(values, "Missing django-debug-toolbar tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.11.1"))

    def test_pyyaml_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.1"))

    def test_jinja2_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "jinja2")
        self.assertTrue(values, "Missing jinja2 tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.3"))

    def test_httplib2_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "httplib2")
        self.assertTrue(values, "Missing httplib2 tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.19.0"))

    def test_cryptography_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "cryptography")
        self.assertTrue(values, "Missing cryptography tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.3.2"))

    def test_markupsafe_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "MarkupSafe")
        self.assertTrue(values, "Missing MarkupSafe tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))

    def test_requests_tests_python2_libraries_req_txt(self):
        values = pins("tests/python2-libraries/requirements.txt", "requests")
        self.assertTrue(values, "Missing requests tests/python2-libraries/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.27.1"))

    def test_eventlet_tests_eventlet_req_txt(self):
        values = pins("tests/eventlet/requirements.txt", "eventlet")
        self.assertTrue(values, "Missing eventlet tests/eventlet/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.31.0"))

    def test_jinja2_tests_eventlet_req_txt(self):
        values = pins("tests/eventlet/requirements.txt", "jinja2")
        self.assertTrue(values, "Missing jinja2 tests/eventlet/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.3"))

    def test_markupsafe_tests_eventlet_req_txt(self):
        values = pins("tests/eventlet/requirements.txt", "MarkupSafe")
        self.assertTrue(values, "Missing MarkupSafe tests/eventlet/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))

    def test_pyyaml_builder_gen_dockerfile_req_txt(self):
        values = pins("builder/gen-dockerfile/requirements.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml builder/gen-dockerfile/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.1"))

    def test_pyyaml_scripts_req_test_txt(self):
        values = pins("scripts/requirements-test.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml scripts/req-test.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.1"))


if __name__ == "__main__":
    unittest.main()
