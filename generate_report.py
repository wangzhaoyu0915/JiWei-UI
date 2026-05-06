# data:2026/4/28
# file:generate_report
# Author:Codex
import subprocess

from utils.handle_path import CasePath


def generate_allure_report():
    """Generate Allure HTML report from pytest allure result files."""
    results_dir = CasePath.rootpath / 'output' / 'allure-results'
    report_dir = CasePath.rootpath / 'output' / 'allure-report'
    subprocess.run(
        [
            'npx',
            'allure-commandline',
            'generate',
            str(results_dir),
            '-o',
            str(report_dir),
            '--clean',
        ],
        check=True,
    )
    print(f'Allure报告已生成：{report_dir / "index.html"}')


if __name__ == '__main__':
    generate_allure_report()
