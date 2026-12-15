from playwright.sync_api import sync_playwright, expect


def test_empty_courses_list():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state='browser-state.json')
        page = context.new_page()

        page.goto(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course"
            "/#/courses",
        )
        title_text = page.get_by_test_id('courses-list-toolbar-title-text')
        expect(title_text).to_be_visible()
        expect(title_text).to_have_text('Courses')

        icon = page.get_by_test_id('courses-list-empty-view-icon')
        expect(icon).to_be_visible()

        result = page.get_by_test_id('courses-list-empty-view-title-text')
        expect(result).to_be_visible()
        expect(result).to_have_text('There is no results')

        description = page.get_by_test_id('courses-list-empty-view-description-text')
        expect(description).to_be_visible()
        expect(description).to_have_text(
            'Results from the load test pipeline will be displayed here',
        )
