import { expect, test } from '@playwright/test';

test('hover identifies a card without a native tooltip and pickup reveals its partner', async ({page}) => {
  const manuscript = `# Tooltip fixture
## Workshop
Make a kit.

**Goals**
- Build -- Kit
**Items**
- Frame
- Tool

  Tool explanation.

- Kit
**Combinations**
- Frame [preserve] + Tool [preserve] -> Kit
`;
  await page.route('**/tooltip-fixture.md', route =>
    route.fulfill({contentType:'text/markdown',body:manuscript}));
  await page.goto('/index.html?story=tooltip-fixture.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  await page.getByRole('button',{name:'Begin',exact:true}).click();
  const frame = page.locator('[data-item="name:Frame"]');
  await frame.hover();
  expect(await frame.getAttribute('title')).toBeNull();
  await expect(frame).toHaveAccessibleName('Frame');
  await expect(frame).toHaveClass(/\bpressed\b/);
  const tool = page.locator('[data-item="name:Tool"]');
  await expect(tool).not.toHaveClass(/\bpossible\b/);
  await page.mouse.down();
  await expect(tool).toHaveClass(/\bpossible\b/);
  expect(await tool.getAttribute('title')).toBeNull();
  await page.mouse.up();
});
