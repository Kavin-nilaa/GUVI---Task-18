"""Runs the Behave tests and builds the Allure JSON and HTML reports."""
import shutil
import subprocess
import sys

RESULTS = "reports/allure-results"  # Allure JSON report
HTML = "reports/allure-report"      # Allure HTML report


class TestRunner:
    """Executes the tests, then generates the reports."""

    def run_tests(self):
        shutil.rmtree("reports", ignore_errors=True)
        command = [
            sys.executable, "-m", "behave",
            "-f", "allure_behave.formatter:AllureFormatter", "-o", RESULTS,
            "-f", "pretty",
        ]
        return subprocess.run(command, check=False).returncode

    def generate_html(self):
        allure_cli = shutil.which("allure")
        if not allure_cli:
            print("Allure CLI not found. JSON results are in", RESULTS)
            return
        subprocess.run(
            [allure_cli, "generate", RESULTS, "-o", HTML, "--clean", "--single-file"],
            check=False,
        )
        print(f"HTML report: {HTML}/index.html")


if __name__ == "__main__":
    runner = TestRunner()
    exit_code = runner.run_tests()
    runner.generate_html()
    sys.exit(exit_code)
