from pathlib import Path

import pytest

from utils.handle_path import CasePath


def _safe_name(name):
    return ''.join(char if char.isalnum() or char in ('-', '_') else '_' for char in name)


def _latest_log_file():
    if not CasePath.logpath.exists():
        return None
    log_files = sorted(CasePath.logpath.glob('casebill_*.log'), key=lambda item: item.stat().st_mtime, reverse=True)
    return log_files[0] if log_files else None


def _attach_file_to_allure(file_path, name, attachment_type):
    try:
        import allure
    except ModuleNotFoundError:
        return
    if file_path and Path(file_path).exists():
        allure.attach.file(str(file_path), name=name, attachment_type=attachment_type)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != 'call' or not report.failed:
        return

    try:
        import allure
        from allure_commons.types import AttachmentType
    except ModuleNotFoundError:
        return

    safe_test_name = _safe_name(item.nodeid)
    screenshot_dir = CasePath.rootpath / 'output' / 'screenshots'
    page_source_dir = CasePath.rootpath / 'output' / 'page_source'
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    page_source_dir.mkdir(parents=True, exist_ok=True)

    try:
        from common.comm_driver import page

        screenshot_path = screenshot_dir / f'{safe_test_name}.png'
        html_path = page_source_dir / f'{safe_test_name}.html'

        page.screenshot(path=str(screenshot_path), full_page=True)
        html_path.write_text(page.content(), encoding='utf-8')

        allure.attach.file(str(screenshot_path), name='失败截图', attachment_type=AttachmentType.PNG)
        allure.attach.file(str(html_path), name='页面源码', attachment_type=AttachmentType.HTML)
        allure.attach(page.url, name='失败页面URL', attachment_type=AttachmentType.TEXT)
    except Exception as error:
        allure.attach(str(error), name='失败现场采集异常', attachment_type=AttachmentType.TEXT)

    latest_log = _latest_log_file()
    _attach_file_to_allure(latest_log, '本次执行日志', AttachmentType.TEXT)


def pytest_sessionfinish(session, exitstatus):
    results_dir = CasePath.rootpath / 'output' / 'allure-results'
    results_dir.mkdir(parents=True, exist_ok=True)
    environment_file = results_dir / 'environment.properties'
    environment_file.write_text(
        '\n'.join([
            'Project=纪委资金管理系统UI自动化',
            'Framework=pytest + Playwright',
            'Report=Allure',
        ]),
        encoding='utf-8',
    )
