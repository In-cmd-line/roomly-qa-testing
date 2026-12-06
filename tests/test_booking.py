from datetime import date, timedelta

import pytest
from playwright.sync_api import Page, expect

tomorrow = (date.today() + timedelta(days=1)).isoformat()


def test_successful_booking(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Переговорная").select_option("large")
    page.get_by_label("Дата").fill(tomorrow)
    page.get_by_label("Начало").fill("10:00")
    page.get_by_label("Окончание").fill("11:00")
    page.get_by_label("Участники").fill("5")
    page.get_by_label("Ваше имя").fill("Test")
    page.get_by_label("Рабочая почта").fill("test@example.com")
    page.get_by_role("button", name="Забронировать").click()
    expect(page.locator("#form-status")).to_contain_text(
        f"Большая, {tomorrow}, 10:00–11:00 · Test"
    )


def test_invalid_booking(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Переговорная").select_option("small")
    page.get_by_label("Дата").fill(tomorrow)
    page.get_by_label("Начало").fill("10:00")
    page.get_by_label("Окончание").fill("11:00")
    page.get_by_label("Участники").fill("5")
    page.get_by_label("Ваше имя").fill("Test")
    page.get_by_label("Рабочая почта").fill("test@example.com")
    page.get_by_role("button", name="Забронировать").click()
    expect(page.locator("#form-status")).to_contain_text(
        "Проверьте, пожалуйста, заполнение формы."
    )
    expect(page.locator('[data-error-for="participants"]')).to_have_text(
        "В комнате максимум 4 участника."
    )


@pytest.mark.xfail(
    strict=True,
    reason="BUG-01: отсутствует проверка минимальной длительности бронирования",
    raises=AssertionError
)
def test_discovered_defect(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Переговорная").select_option("large")
    page.get_by_label("Дата").fill(tomorrow)
    page.get_by_label("Начало").fill("10:00")
    page.get_by_label("Окончание").fill("10:15")
    page.get_by_label("Участники").fill("1")
    page.get_by_label("Ваше имя").fill("Test")
    page.get_by_label("Рабочая почта").fill("test@example.com")
    page.get_by_role("button", name="Забронировать").click()
    expect(page.locator("#form-status")).to_contain_text(
        "Проверьте, пожалуйста, заполнение формы."
    )
