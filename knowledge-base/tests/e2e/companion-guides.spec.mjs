import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

test('category-only filters retain references without an operating system tag', async ({ page }) => {
  await page.goto('all-guides/?q=Brave%20Search&category=application-setup');
  const reference = page.getByRole('link', { name: 'Add Brave Search to Chrome' });
  await expect(reference).toBeVisible();
  await expect(page.locator('[data-directory-status]')).toHaveText('1 result.');

  const operatingSystem = page.locator('[data-directory-os]');
  await operatingSystem.selectOption('windows');
  await expect(reference).toBeHidden();
  await operatingSystem.selectOption('');
  await expect(reference).toBeVisible();
  await page.locator('[data-directory-category]').selectOption('troubleshooting');
  await expect(reference).toBeHidden();
});

test('the directory finds attached companion text with and without the primary index', async ({ page }) => {
  const query = 'all-guides/?q=JBR&category=troubleshooting';
  const result = page.getByRole('link', { name: 'Software Troubleshooting and Configurations' });
  const status = page.locator('[data-directory-status]');

  await page.goto(query);
  await expect(result).toBeVisible();
  await expect(status).toHaveText('1 result.');

  await page.route('**/data/search-index.json', (route) => route.abort());
  await page.reload();
  await expect(result).toBeVisible();
  await expect(status).toHaveText(/Full-text index is unavailable.*1 result\./u);
});

test('Windows companions show policy scope, servicing channels, and the original table boundaries', async ({ page }) => {
  const companion = page.locator('.guide-companion');

  await page.goto('guides/windows/block-specific-driver-installation/#companion-windows-block-driver-installation-companion');
  await expect(companion.getByText('One device instance', { exact: true })).toBeVisible();
  await expect(companion.getByText('Devices that share a hardware ID', { exact: true })).toBeVisible();
  await expect(companion.locator('.notice--warning')).toContainText('can make installed devices unusable');

  await page.goto('guides/windows/troubleshooting-and-tweaks/#companion-windows-troubleshooting-compendium-companion');
  await expect(companion.getByText('Windows 10 IoT Enterprise LTSC 2021', { exact: true })).toBeVisible();
  await expect(companion.getByRole('link', { name: 'KB5015684', exact: true })).toHaveAttribute('href', /^https:\/\/support\.microsoft\.com\//u);
  await expect(companion.getByRole('table').getByRole('row')).toHaveCount(11);

  await page.goto('guides/windows/powershell-and-cmd-commands/#companion-windows-powershell-cmd-companion');
  const tables = companion.getByRole('table');
  await expect(tables).toHaveCount(3);
  await expect(tables.nth(0).getByRole('row')).toHaveCount(7);
  await expect(tables.nth(1).getByRole('row')).toHaveCount(2);
  await expect(tables.nth(2).getByRole('row')).toHaveCount(2);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  expect(overflow).toBeLessThanOrEqual(1);

  const results = await new AxeBuilder({ page }).include('.guide-companion').analyze();
  expect(results.violations.filter(({ impact }) => impact === 'serious' || impact === 'critical')).toEqual([]);
});
