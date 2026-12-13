import {test} from 'node:test';
import assert from 'node:assert/strict';
import {catalogueStoryStatus} from '../src/web/chapter-recovery.ts';

test('catalogue only continues supported progress with a positive header', () => {
  for (const raw of [null, 'bad', '{"version":2,"canContinue":true}', '{"state":{"chapter":4}}', '{"version":1,"canContinue":false}']) {
    assert.equal(catalogueStoryStatus(raw).canContinue,false);
  }
  assert.equal(catalogueStoryStatus('{"version":1,"canContinue":true}').canContinue,true);
});
