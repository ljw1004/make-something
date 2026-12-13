import {test} from 'node:test';
import assert from 'node:assert/strict';
import {restoreCarouselResume} from '../src/web/dialog-context.ts';

test('a resumed reading belongs to a visited chapter and cannot hide a pending discovery', () => {
  const chapter = {kind:'chapter', chapter:2, scrollTop:75};
  const visited = [0,2,3];
  assert.deepEqual(restoreCarouselResume(chapter, undefined, visited), chapter);
  for (const invalid of [undefined, 1, 4, '2', null, NaN, -1]) {
    assert.equal(restoreCarouselResume({...chapter, chapter:invalid}, undefined, visited), undefined);
  }
  assert.equal(restoreCarouselResume(chapter, 'wonder', visited), undefined);
  assert.equal(restoreCarouselResume({kind:'pending', key:'wrong'}, 'wonder', visited), undefined);
  assert.deepEqual(restoreCarouselResume({kind:'pending', key:'wonder', scrollTop:-2}, 'wonder', visited),
    {kind:'pending', key:'wonder', scrollTop:0});
});
