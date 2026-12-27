import {playerFontsReady, prepareEmphasis} from './player-fonts.ts';
import {layoutRect, previewScale} from './device-preview.ts';
import { combinationHaptic } from './haptics.ts';
import {validCentre} from '../story/coordinates.ts';
import {coordinateEntries} from '../lint/coordinates.ts';
import { restoreCarouselResume, type CarouselResume, type DialogContext } from './dialog-context.ts';
import './style.css';
import './workspace.css';
import './item-artwork.css';
import { parseStory } from '../story/parser.ts';
import type { Placement, Story } from '../story/types.ts';
import { newGame, act, availableTokens, label, chapterComplete, chapterText, matches, recipeFor } from '../engine/game.ts';
import {hotspotDefinition, isFixed, presentHotspots} from '../engine/fixed-items.ts';
import { activeHotspots, background, indexStory } from '../engine/analysis.ts';
import { hotspotPresentation, itemPresentation } from '../engine/presentation.ts';
import type { State, Action } from '../engine/types.ts';
import { checkpoint } from '../debug/checkpoint.ts';
import LintWorker from './lint-worker.ts?worker&inline';
import {browserDebugAvailable, debugGlyph, desktopDebug} from './debug-control.ts';
import { LiveDiagnostics } from './live-diagnostics.ts';
import { markdown, escape } from './markdown.ts';
import { reconcile } from './reconcile.ts';
import { saveProgress, Progress } from './persistence.ts';
import {Run, type Pickup, type View} from './history.ts';
import { encyclopediaBook } from './encyclopedia-book.ts';
import { BookSwipe, readingDrag } from './reading-swipe.ts';
import { encyclopediaEntries, openBook, restoreEncyclopediaHistory, type EncyclopediaHistory } from './encyclopedia.ts';
import { ItemFeedback } from './item-feedback.ts';
import { restoreItemOrder } from './item-order.ts';
import {browserItemText} from '../story/text-only.ts';
import {browserReadings, dismissTextOnlyWonders, hasEncyclopediaExtension} from './item-readings.ts';
import {wonderIcon} from './wonder-icon.ts';
import {watchReadingContrast} from './reading-contrast.ts';
import { storyEntryArrow, closeButton, readingAction, readingBody, readingClose, goalPresentation, type GoalPresentation } from './presentation.ts';
import { captureChapter, isNoopMove, noteChapterAction, displayedGoals, type ChapterSession } from './chapter-session.ts';
import { DraftStore, fingerprint, loadStoryDocument, resolveStoryURL, resolveStoryAsset, storyQuery } from './story-document.ts';
import { AuthoringSession } from './authoring.ts';
import { MobileDebug } from './mobile-debug.ts';
import { recoverPreviewStory, previewNotices } from './live-story.ts';
import { ItemArtwork } from './item-artwork.ts';
import { IconNames } from './icon-names.ts';
import {boardArtwork, coverArtwork, currentArtwork, changedArtwork, lookaheadArtwork, placementArtwork, readingImages, scrollbackArtwork, resultArtwork} from './artwork-plan.ts';
import { arrivalLayout } from './arrival-layout.ts';
import { SlipArtwork, rejectHotspot, slipDrop } from './drop-slip.ts';
import { fitOnBoard, placeCreation, placeHotspotCreation, placeNearCentre, placeAtCentre, viewportBoard, safeBoardBounds, sceneSize, scenePoint, type BoardRect } from './board-geometry.ts';
import { partnerHints } from './partner-hints.ts';
import {createDropResolver, immediateDropTargets, type DropResolution, type DropTarget} from './drop-target.ts';
import {DragTrace} from './drag-trace.ts';
import {DragEdgeScroll} from './drag-scroll.ts';
import {containsPoint, hotspotCentre, hotspotRect, isSceneArtwork, hotspotHTML, hotspotProbeHTML, measureHotspots} from './hotspot-view.ts';
import {tutorialAction, hotspotTutorials, completesHotspotTutorial} from '../engine/tutorial.ts';
import {storyProgressKey} from './progress-keys.ts';
import {recordStoryEntry, recordTutorialShown, TutorialProgress, type TutorialKind} from './tutorial-progress.ts';
import {chooseChapterLesson} from './chapter-tutorial.ts';
import {TutorialOverlay} from './tutorial-overlay.ts';
import {GoalPulses,goalPulseDuration} from './goal-pulses.ts';
import {flyOpeningGoals, goalRows, openingGoals} from './opening-goals.ts';
import {watchGoalContrast} from './goal-contrast.ts';
import { guardGameInput, historyShortcut, HistoryTap, swipeSlop } from './game-input.ts';
import {setHomeScreenIdentity, standaloneDisplay} from './home-screen.ts';
import {finishCarouselLaunch, readCarouselLaunch, type CarouselActivation} from './carousel-launch.ts';
import {leaveForCatalogue, plainNavigation} from './document-navigation.ts';
import {carouselStoryPath, selectStory} from './carousel-selection.ts';
import {completesSwipe, SwipeMotion} from './swipe.ts';

interface CataloguePlayerOptions {
  url: string;
  modality: 'mouse' | 'touch';
  activation?: CarouselActivation;
  drafts: Map<string, DraftStore>;
  onDebugReady: () => void;
  home: () => void;
  trackHome: (offset: number, settling: boolean) => void;
}

export function mountPlayer(workspace: HTMLElement, options?: CataloguePlayerOptions) {
  const lifecycle = new AbortController();
  const signal = lifecycle.signal;
  const app = workspace.querySelector<HTMLDivElement>('#app')!;
  const measuredRect = (element: Element) => layoutRect(element, previewScale(app));
  guardGameInput(app);
  const catalogueURL = new URL(document.body.dataset.catalogue ?? './index.html', location.href);
  let committed = !options;
  let entranceSettled = !options;
  let loadFailed = false;
  let entryShown = false;
  let identity: Story | undefined;
  let leaving = false;
  const iconNames = new IconNames();
  let inputTrace:DragTrace|undefined;
  const surface = app.querySelector<HTMLDivElement>('.game-surface')!;
  const goalContrast = watchGoalContrast(surface, signal, syncReadingInk);
  const dialogLayer = document.createElement('div'); dialogLayer.className = 'game-dialog-layer'; dialogLayer.hidden = true;
  const dialogBackdrop = document.createElement('div'); dialogBackdrop.className = 'game-dialog-backdrop';
  dialogLayer.append(dialogBackdrop);
  app.append(dialogLayer);
  let chapterLesson: {chapter: number; kind: TutorialKind | 'none'} | undefined;
  const tutorialOverlay = new TutorialOverlay(app, kind => {
    rememberChapterLesson(kind);
    return recordTutorialShown(documentURL, kind);
  });
  function rememberChapterLesson(kind: TutorialKind | 'none') {
    if (chapterLesson?.chapter === state.chapter && chapterLesson.kind === kind) return;
    chapterLesson = {chapter:state.chapter, kind};
    save();
  }
  let tutorialProgress: TutorialProgress | undefined;
  let hotspotTutorialRecipe: string | undefined;
  let tutorialSaveError = '', progressSaveError = '';
  let story: Story, state: State, chapterSession: ChapterSession, authoring: AuthoringSession | undefined;
  let manuscriptBaseURL = '';
  let documentURL = '', storyID = '', previewText = '', saveError = '';
  let measuring = false, previewing = false, progress: Progress | undefined, run: Run | undefined;
  let itemOrder: string[] = [];
  let expectedScroll = 0;
  // Presentation only: engine progression and arrival layout are committed once,
  // before scrolling. Keep fractions so resize/redraw can replace the viewport.
  let chapterSlide: {state: State; story: Story; from: number; to: number; position: number; started: number; frame: number; outgoingReading?: number} | undefined;
  let previewTimer: ReturnType<typeof setTimeout> | undefined;
  let goalView: GoalPresentation | undefined, goalTimers: ReturnType<typeof setTimeout>[] = [];
  let storyStarted = false;
  let entryContext: ReturnType<typeof readCarouselLaunch> | undefined;
  let dialogContext: DialogContext | undefined;
  let dialogOpener: HTMLElement | undefined;
  let carouselResume: CarouselResume | undefined;
  let entryResume: CarouselResume | undefined, showEntryIntroduction = false;
  let encyclopediaScroll = 0;
  let encyclopediaHistory: EncyclopediaHistory = {};
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const goalPulses = new GoalPulses(surface, () => ({
    blocked: !storyStarted || starting || !entranceSettled || mobileDebug.isOpen || document.hidden,
    reducedMotion: reducedMotion.matches,
  }));
  let createAuthoring: (() => AuthoringSession) | undefined;
  const itemArtwork = new ItemArtwork();
  const slipArtwork = new SlipArtwork();
  const discovery = wonderIcon(app, slipArtwork, reducedMotion, signal, scheduleTutorialUpdate);
  const readingContrast = watchReadingContrast(surface, dialogLayer, readingScene, signal);
  let starting = true;
  let pendingArtwork: object | undefined;
  let artworkStatusTimer: ReturnType<typeof setTimeout> | undefined;
  let artworkFrame = 0;
  let preloadedState: State | undefined, preloadedStory: Story | undefined, preloadedStarted = false;

  function cancelArtworkWait() {
    pendingArtwork = undefined;
    clearTimeout(artworkStatusTimer); app.querySelector('.artwork-loading')?.remove();
    surface.removeAttribute('aria-busy'); surface.inert = !!dialogContext; dialogLayer.inert = false;
  }
  function actionError(error: unknown) {
    modal(`<p>${escape((error as Error).message)}</p><button data-command="close">Close</button>`);
  }
  /** Preserve the current view until the next layout has its own dimensions. */
  function withArtwork(paths: string[], apply: () => void) {
    if (pendingArtwork) return;
    const run = () => { try { apply(); } catch (error) { actionError(error); } };
    const prepared = itemArtwork.prepare(paths, asset);
    if (!prepared) { run(); return; }
    const pending = pendingArtwork = {}, before = state, source = story;
    surface.setAttribute('aria-busy', 'true'); surface.inert = true; dialogLayer.inert = true;
    artworkStatusTimer = setTimeout(() => {
      const status = document.createElement('p'); status.className = 'artwork-loading';
      status.setAttribute('role', 'status'); status.textContent = 'Loading artwork…'; app.append(status);
    }, 150);
    void prepared.then(() => {
      if (pendingArtwork !== pending) return;
      cancelArtworkWait();
      if (state === before && story === source) run();
    });
  }
  window.addEventListener('online', () => {
    itemArtwork.retryFailures();
    if (starting || loadFailed || leaving || !state) return;
    const source = story, before = state;
    const prepared = itemArtwork.prepare(storyStarted ? currentArtwork(story, state) : coverArtwork(story), asset);
    if (prepared) void prepared.then(() => { if (!signal.aborted && !starting && !loadFailed && !leaving && story === source && state === before) render(false, false); });
    preloadedState = undefined; scheduleArtwork();
  }, {signal});
  function scheduleArtwork() {
    if (preloadedState === state && preloadedStory === story && preloadedStarted === storyStarted) return;
    preloadedState = state; preloadedStory = story; preloadedStarted = storyStarted;
    cancelAnimationFrame(artworkFrame);
    // Let the prepared cover/chapter paint before starting speculative work.
    artworkFrame = requestAnimationFrame(() => {
      artworkFrame = requestAnimationFrame(() => {
        try {
          itemArtwork.preload(lookaheadArtwork(story, state, storyStarted), asset);
          if (storyStarted) {
            const source = story, before = state, prepared = itemArtwork.prepare(scrollbackArtwork(story, state), asset);
            if (prepared) void prepared.then(() => { if (!signal.aborted && !starting && !loadFailed && !leaving && story === source && state === before) render(false, false); });
          }
        }
        catch { /* Incomplete drafts still display their current chapter. */ }
      });
    });
  }
  const creationLabels = new Map<string, ReturnType<typeof setTimeout>>();
  function clearCreationLabels() {
    creationLabels.forEach(timer => clearTimeout(timer)); creationLabels.clear();
  }
  function announceCreation(id: string) {
    clearTimeout(creationLabels.get(id));
    creationLabels.set(id, setTimeout(() => { creationLabels.delete(id); tile(id)?.classList.remove('newly-created'); }, 1700));
  }
  const mobileDebug = new MobileDebug(jumpToCheckpoint, updateEditingIndicators);
  const imageGeometry = (image?: string) => viewportBoard(app.clientWidth, app.clientHeight, itemArtwork.dimensions(image, asset));
  const boardGeometry = (chapter = state.chapter) => imageGeometry(background(story, chapter));
  let safeInsets = {top:0, right:0, bottom:0, left:0};
  const safeBounds = (geometry: ReturnType<typeof boardGeometry>) => safeBoardBounds(geometry, safeInsets);
  const elementGeometry = (element: HTMLElement) => boardGeometry(Number(element.closest<HTMLElement>('[data-chapter]')!.dataset.chapter));
  const name = (id: string) => label(story, state, id);
  const key = () => storyProgressKey(documentURL);
  const asset = (path: string) => {
    try { return resolveStoryAsset(path, authoring?.assetBaseURL ?? manuscriptBaseURL); }
    catch { return 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg"/%3E'; }
  };
  function parse(text: string): Story {
    try { return parseStory(text, { id: storyID, file: documentURL }); }
    catch (error) {
      const partial = parseStory('', { id: storyID, file: documentURL });
      partial.diagnostics.push({ severity: 'error', code: 'parse-recovery', message: (error as Error).message, source: partial.source, span: { from: 0, to: text.length }, stage: 'fast' });
      return partial;
    }
  }
  function cancelGoalTimers() { goalTimers.forEach(clearTimeout); goalTimers = []; }
  function resetGoalView() { cancelGoalTimers(); goalView = undefined; goalPulses.reset(); }
  function settleGoalEntrance() {
    if (goalView?.phase !== 'leaving') return;
    cancelGoalTimers(); goalView = { ...goalView, phase: 'arrow' };
    app.querySelector('.goals-leaving')?.remove();
    const arrow = app.querySelector<HTMLButtonElement>('.chapter-next'); if (arrow) { arrow.classList.remove('entering'); arrow.disabled = false; }
  }
  function animateGoalEntrance() {
    const current = goalView;
    goalTimers.push(setTimeout(() => { if (goalView === current) settleGoalEntrance(); }, goalPulseDuration));
  }
  reducedMotion.addEventListener('change', () => { if (reducedMotion.matches) settleGoalEntrance(); goalPulses.refreshMotion(); }, {signal});

  function currentView(): View {
    return {chapterView:chapterSlide?.to ?? boardPress?.index ?? expectedScroll / Math.max(1,app.clientWidth),
      encyclopedia:{...encyclopediaHistory},carouselResume,chapterLesson};
  }
  function chapterVisit(index:number):ChapterSession {
    return index===state.chapter ? chapterSession : run?.visits.get(index) ?? chapterSession;
  }
  function hasLaterRedo() { return !previewing && !!run?.data.future.some(f=>f.chapter>state.chapter); }
  function save() {
    if (measuring || !storyStarted || !committed || previewing || starting || loadFailed || !run || run.state!==state) return;
    const settled = run;
    saveProgress(() => progress!.write(settled,currentView()),showSaveError);
  }
  function recordOpening() {
    if (previewing) return;
    run = new Run(story);
    run.record(state);
    chapterSession=run.session; itemOrder=run.order;
  }
  function dismissNotice() {
    state = act(story,state,{type:'dismiss'});
    if (!previewing) run?.record(state,{type:'dismiss'});
  }
  // A departure or pickup can leave the next reading queued without opening it yet.
  function acknowledgeReading() {
    dismissNotice();
    while (state.pending[0]?.kind === 'wonder' && !browserItemText(state.pending[0].markdown)) dismissNotice();
  }
  function installRun(candidate:Run,view:View) {
    run=candidate; state=run.state; itemOrder=run.order;
    chapterSession=run.session;
    chapterLesson=view.chapterLesson;
    encyclopediaHistory=restoreEncyclopediaHistory(view.encyclopedia);
    encyclopediaScroll=0;
  }
  function presentRun(candidate:Run,view:View,restart=false) {
    withArtwork([...currentArtwork(story,candidate.state),...scrollbackArtwork(story,candidate.state),...layoutArtwork(candidate)],()=>{
      resetGoalView(); clearCreationLabels(); feedback.clear(); closeDialog();
      carouselResume=undefined; installRun(candidate,view);
      renderRestored(true);
      setScroll(view.chapterView*app.clientWidth);
      if (restart && !dialogContext) showChapterEntry();
      authoring?.revealCurrentChapter();
      save();
    });
  }
  function layoutArtwork(candidate:Run) {
    const paths:string[]=[];
    for (const visit of candidate.visits.values()) {
      const step=candidate.data.past[visit.cut-1];
      if (step.divider===undefined || step.place) paths.push(...currentArtwork(story,visit.entry));
    }
    // A corrected move or creation may be on an earlier board, or the
    // item may already be consumed at the cursor. Load its scene as it was.
    if (candidate.data.past.some(s=>s.place && s.arrival===undefined)) {
      const replay=new Run(story);
      for (const step of candidate.data.past) {
        replay.apply(step);
        if (step.place && step.arrival===undefined) {
          paths.push(...boardArtwork(story,replay.state,replay.state.tokens[step.place[0]].chapter));
        }
      }
    }
    return paths;
  }
  /** The planner supplies actions without image dimensions. Measure each missing
   * layout where it occurred, before applying later moves or acknowledgments. */
  function renderRestored(finish:boolean) {
    const original=run!;
    const {past,chapters,future}=original.data;
    const needsLayout=past.some(step=>step.place || step.arrival!==undefined && step.divider===undefined);
    if (needsLayout) {
      const replay=new Run(story,chapters);
      measuring=true;
      try {
        for (const step of past) {
          replay.apply(step);
          const pack=step.arrival!==undefined && step.divider===undefined;
          if (!pack && !step.place) continue;
          // Draw just the affected scene. Do not display readings or credit tutorials.
          const chapter=step.place ? replay.state.tokens[step.place[0]]?.chapter : replay.state.chapter;
          if (chapter===undefined) continue;
          state={...replay.state,visited:[chapter]};
          itemOrder=replay.order;
          resetGoalView();
          // A revised arrival only needs space for new supplies and carries.
          // Keep items with compatible saved placements fixed during packing.
          const added=step.arrival!==undefined && step.place?.some(id=>!state.tokens[id].hotspot);
          render(added ? step.place : pack,false,pack);
          replay.state.arrivalDivider=state.arrivalDivider;
          for (const id of step.place ?? []) {
            const token=state.tokens[id], element=tile(id);
            if (!token || !element) continue;
            const board=safeBounds(boardGeometry(token.chapter)), size=layoutSize(element);
            const centre={x:token.x+size.width/2,y:token.y+size.height/2};
            if (token.hotspot) {
              const target=panel(token.chapter)?.querySelector<HTMLElement>(`[data-hotspot="${CSS.escape(token.hotspot)}"]`);
              if (!target) continue;
              const region=chapterHotspotRegion(token.chapter,token.hotspot,target);
              if (containsPoint(region,centre)) continue;
              const point=authoredPosition(step.action?.type==='combine' ? 'create' : 'place',id,token.hotspot,token.chapter) ??
                fitOnBoard(region.x+(region.width-size.width)/2,region.y+(region.height-size.height)/2,size.width,size.height,board);
              Object.assign(token,point);
              if (step.action?.type==='move') Object.assign(step.action,point);
              if (step.action?.type==='combine') step.positions=[[id,token.x,token.y]];
              positionTile(element,token);
              continue;
            }
            const occupied=[...chapterItemRects(token.chapter,id),...chapterObstacles(token.chapter)];
            Object.assign(token,placeNearCentre(centre,size,occupied,iconNames.creationBounds(element,board),board));
            step.positions=(step.positions ?? []).filter(([item])=>item!==id);
            step.positions.push([id,token.x,token.y]);
            positionTile(element,token);
          }
          delete step.place;
          if (step.arrival!==undefined) replay.measureArrival();
        }
        replay.data.future=future;
        run=replay.finish();
      } finally {
        measuring=false; resetGoalView();
        state=run!.state; itemOrder=run!.order; chapterSession=run!.session;
      }
    }
    render(false,finish);
  }
  function navigateHistory(direction:'undo'|'redo') {
    if (!run || previewing || pendingArtwork || dialogContext || starting || leaving) return;
    try {
      const next=run.navigate(direction,currentView());
      if (next) presentRun(next.run,next.view);
    } catch (error) { actionError(error); }
  }
  function restartVisit(index:number) {
    if (previewing) {
      if (index===state.chapter) {
        closeDialog(); resetGoalView(); clearCreationLabels();
        state=structuredClone(chapterSession.entry); itemOrder=chapterSession.itemOrder ?? [];
        chapterSession=captureChapter(state,itemOrder); render(); scrollToCurrentChapter();
      }
      return;
    }
    const visit=run?.visits.get(index);
    if (!run || !visit) return;
    const candidate=run.prefix(visit.cut).finish();
    presentRun(candidate,{chapterView:candidate.state.visited.length-1,encyclopedia:{...encyclopediaHistory}},true);
  }
  let landGoals: (() => void) | undefined;
  function readingScene() {
    const chapter = dialogContext?.kind === 'chapter' || dialogContext?.kind === 'confirm' ? dialogContext.chapter : state.chapter;
    return surface.querySelector<HTMLElement>(`.scene-page[data-chapter="${chapter}"]`);
  }
  function syncReadingInk() {
    const ink = dialogLayer.querySelector('dialog .intro-goals') ? readingScene()?.dataset.goalInk : undefined;
    if (dialogLayer.dataset.goalInk === ink) return;
    readingContrast.schedule();
    if (ink) dialogLayer.dataset.goalInk = ink;
    else delete dialogLayer.dataset.goalInk;
  }
  function moveGoals(destination: 'board' | 'reading') {
    if (landGoals || reducedMotion.matches || document.hidden || !dialogContext) return;
    const opener = dialogOpener;
    landGoals = flyOpeningGoals(app, readingScene(), destination, () => {
      landGoals = undefined;
      // The board button was hidden when closeDialog tried to restore focus.
      if (document.activeElement === document.body && opener?.matches('.objective-overlay')) {
        opener.focus({preventScroll:true});
      }
      scheduleTutorialUpdate();
    });
  }
  function updateTutorial() {
    try { updateTutorialCue(); }
    finally { goalPulses.update(); }
  }
  function updateTutorialCue() {
    tutorialOverlay.dragging(!!drag || !!hotspotPress);
    if (previewing || landGoals || discovery.moving || chapterSlide || !entranceSettled || !storyStarted || !tutorialProgress || dialogContext || state.pending.length || mobileDebug.isOpen) {
      tutorialOverlay.show(); return;
    }
    const {combinations, completion} = tutorialProgress;
    const remainingGoals = state.chapter === 0 && chapterLesson?.kind === 'remaining-goals';
    if (combinations === 1 || remainingGoals) {
      if (drag && !remainingGoals) {
        const chapter = dragDestination(drag, drag.point).chapter;
        const scene = panel(chapter);
        if (scene) {
          drag.resolve ??= createDropResolver(story, state, drag.id);
          drag.tutorialChapter = chapter;
          const partners = immediateDropTargets(drag.resolve, dropTargets(scene, chapter));
          if (tutorialOverlay.show({kind:'explore', target:drag.el, partners})) return;
        }
      } else if ((remainingGoals || !hotspotPress) && goalView?.phase === 'goals' && !state.completed) {
        const goals = surface.querySelector<HTMLElement>('.scene-page[data-active] .objective-overlay:not(:disabled)');
        if (goals && tutorialOverlay.show({kind:remainingGoals ? 'remaining-goals' : 'explore', target:goals})) return;
      }
      tutorialOverlay.show(); return;
    }
    // Real dragging hides the animated demonstration, which resumes from live positions.
    if (drag || hotspotPress) return;
    if (combinations === 0) {
      if (state.chapter === 0) {
        try {
          const action = tutorialAction(story, state);
          const source = action && tile(action.a);
          const receiver = action?.b ?? action?.hotspot;
          const target = receiver && (tile(receiver) ?? panel(0)?.querySelector<HTMLElement>(`[data-hotspot="${CSS.escape(receiver)}"]`));
          if (source && target && tutorialOverlay.show({kind:'drag', source, target})) return;
        } catch { /* An incomplete live draft may have no opening move. */ }
      }
      tutorialOverlay.show(); return;
    }
    if (chapterSession.entry.chapter !== state.chapter) { tutorialOverlay.show(); return; }
    if (chapterLesson?.chapter !== state.chapter) rememberChapterLesson(chooseChapterLesson(story, chapterSession.entry, completion, tutorialProgress.goalsOpened));
    const lesson = chapterLesson?.kind;
    if (lesson === 'options') {
      const goals = surface.querySelector<HTMLElement>('.scene-page[data-active] .objective-overlay:not(:disabled)');
      if (chapterSession.combinations >= 2 && !tutorialProgress.goalsOpened && goalView?.phase === 'goals' && !state.completed && goals &&
          tutorialOverlay.show({kind:'options', target:goals})) return;
      tutorialOverlay.show(); return;
    }
    if (lesson !== 'hotspot' && chapterSession.combinations === 0) { tutorialOverlay.show(); return; }
    if (lesson === 'hotspot' && !completion.hotspotDone) {
      try {
        const scene = panel(state.chapter);
        if (scene) for (const opportunity of hotspotTutorials(story, state, hotspotTutorialRecipe)) {
          const sources = opportunity.sources.map(id => tile(id));
          const target = [...scene.querySelectorAll<HTMLElement>('[data-hotspot]')].find(el => el.dataset.hotspot === opportunity.hotspot);
          const receiver = opportunity.receiver ? tile(opportunity.receiver) : undefined;
          if (!target || sources.some(source => !source) || (opportunity.receiver && !receiver)) continue;
          const elements = sources as HTMLElement[], destination = (receiver ?? target).getBoundingClientRect();
          const point = {x: destination.x + destination.width / 2, y: destination.y + destination.height / 2};
          const source = elements[0].getBoundingClientRect();
          const resolution = createDropResolver(story, state, opportunity.sources[0])(point,
            {x: point.x - source.width / 2, y: point.y - source.height / 2, width: source.width, height: source.height}, dropTargets(scene, state.chapter));
          // Do not demonstrate a drop stolen by an overlapping item or a different operation.
          const valid = opportunity.receiver
            ? resolution.action && recipeFor(story, state, resolution.action)?.id === opportunity.recipe
            : !resolution.action && !resolution.ambiguous.length && resolution.target?.dataset.hotspot === opportunity.hotspot;
          if (valid && tutorialOverlay.show({kind: 'hotspot', sources: elements, target, receiver})) {
            hotspotTutorialRecipe = opportunity.recipe; return;
          }
        }
      } catch { /* An incomplete live draft must not interrupt play. */ }
    }
    if (lesson === 'encyclopedia' && !completion.encyclopediaDone) {
      const targets = panel(state.chapter)?.querySelectorAll<HTMLElement>('[data-item],[data-hotspot]') ?? [];
      const candidates = Array.from(targets, target => ({target, id:target.dataset.item ?? target.dataset.hotspot!}))
        .filter(({id}) => state.tokens[id] && !chapterSession.entry.tokens[id] && hasEncyclopediaExtension(story, state, id))
        .sort((a,b) => (state.tokens[b.id].firstSeen?.order ?? 0) - (state.tokens[a.id].firstSeen?.order ?? 0));
      for (const {target} of candidates) {
        if (tutorialOverlay.show({kind:lesson, target})) return;
      }
    }
    tutorialOverlay.show();
  }
  function showSaveError(error: string) {
    progressSaveError = error; renderSaveError();
  }
  function renderSaveError() {
    const error = progressSaveError || tutorialSaveError; saveError = error;
    const toggle = app.querySelector<HTMLElement>('.debug-toggle'); if (toggle) toggle.dataset.saveError = String(!!saveError);
    let alert = app.querySelector<HTMLParagraphElement>('.save-alert');
    if (error) { if (!alert) { alert = document.createElement('p'); alert.className = 'save-alert'; app.append(alert); } alert.setAttribute('role', 'alert'); alert.textContent = error; }
    else alert?.remove();
  }
  function updateEditingIndicators() {
    if (!browserDebugAvailable() || !authoring) {
      app.querySelector('.debug-toggle')?.remove();
      app.querySelector('.draft-warning')?.remove();
      updateTutorial();
      return;
    }
    let toggle = app.querySelector<HTMLButtonElement>('.debug-toggle');
    if (!toggle) {
      toggle = document.createElement('button'); toggle.className = 'debug-button debug-toggle'; toggle.dataset.command = 'debug';
      toggle.setAttribute('aria-label', 'Toggle debug panel');
      app.append(toggle);
    }
    const edited = String(authoring.edited);
    if (toggle.dataset.edited !== edited) {
      toggle.dataset.edited = edited;
      toggle.classList.toggle('edit-indicator', authoring.edited);
      toggle.innerHTML = authoring.edited
        ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="m15 4 5 5M4 20l5-1L21 7a2 2 0 0 0-4-4L5 15l-1 5Z"/></svg>'
        : debugGlyph;
    }
    toggle.title = authoring.edited ? 'Local edits — toggle debug panel' : 'Toggle debug panel';
    toggle.dataset.saveError = String(!!saveError);
    toggle.setAttribute('aria-controls', desktopDebug.matches ? 'debug-panel' : 'mobile-debug-panel');
    toggle.setAttribute('aria-expanded', String(desktopDebug.matches ? authoring.isOpen : mobileDebug.isOpen));
    let warning = app.querySelector<HTMLElement>('.draft-warning');
    if (authoring.store.unsaved && !authoring.isOpen) {
      if (!warning) { warning = document.createElement('p'); warning.className = 'draft-warning'; warning.setAttribute('role', 'alert'); app.append(warning); }
      warning.textContent = desktopDebug.matches
        ? 'Your edit is only in memory. Open the debug panel and copy the text before leaving.'
        : 'Your edit is only in memory. Return to the desktop editor and copy the text before leaving.';
    } else warning?.remove();
    updateTutorial();
  }
  function layoutChanged() {
    updateEditingIndicators();
    if (state) { render(false, false); checkText(pausedDraft ?? story, previewText); }
  }

  let diagnostics: LiveDiagnostics | undefined;
  function checkText(parsed: Story, text: string) {
    if (!authoring?.isOpen) return;
    diagnostics ??= new LiveDiagnostics(
      (results, phase) => authoring?.setDiagnostics(results, phase),
      message => authoring?.setPreviewStatus(message),
      new LintWorker(),
    );
    const titleImages = parsed.titleImages ?? [];
    const coordinateChapters = [...new Set(coordinateEntries(parsed).map(e => e.chapter))];
    const prepared = itemArtwork.prepare([...placementArtwork(parsed), ...coordinateChapters.map(chapter => background(parsed,chapter)).filter((url):url is string=>!!url), ...titleImages.map(image => image.url)], asset);
    if (prepared) {
      diagnostics.check(parsed, text);
      void prepared.then(() => {
        if (!signal.aborted && previewText === text && authoring?.text === text) { diagnostics?.invalidate(); checkText(parsed, text); }
      });
      return;
    }
    const probe = document.createElement('div');
    probe.className = 'board fixed-locations';
    probe.style.cssText = 'position:fixed;left:-10000px;top:0;width:390px;--board-scale:1;visibility:hidden;pointer-events:none';
    probe.innerHTML = hotspotProbeHTML(parsed, h => itemArtwork.hotspot(h, asset), chapter => sceneSize(itemArtwork.dimensions(background(parsed, chapter), asset)));
    document.body.append(probe);
    try {
      diagnostics.check(parsed, text, measureHotspots(probe),
        titleImages.map(image => ({url: image.url, ...itemArtwork.dimensions(image.url, asset) ?? {width: 0, height: 0}})),
        coordinateChapters.map(chapter => ({chapter,...itemArtwork.dimensions(background(parsed,chapter),asset) ?? {width:0,height:0}})));
    }
    finally { probe.remove(); }
  }
  let pausedDraft: Story | undefined;
  let openReadings: {story: Story; pending: State['pending']; actions: State['actions']} | undefined;
  function schedulePreview() {
    // A clean text undo cannot turn a disposable test board into published play.
    run=undefined; progress=undefined;
    previewing = true;
    cancelArtworkWait();
    diagnostics?.invalidate();
    clearTimeout(previewTimer);
    previewTimer = setTimeout(() => { previewTimer = undefined; if (authoring) applyText(authoring.text); }, 90);
  }
  function flushPreview() {
    if (!authoring || authoring.text === previewText) return;
    clearTimeout(previewTimer); previewTimer = undefined; applyText(authoring.text);
  }
  function applyText(text: string) {
    const parsed = parse(text), next = recoverPreviewStory(parsed);
    previewText = text;
    updateHomeScreenIdentity(parsed);
    checkText(parsed, text);
    cancelGesture('story-preview'); feedback.clear(); clearCreationLabels();
    authoring?.setPreviewStatus('');
    if (!storyStarted) {
      // Before Start there is no played inventory to preserve.
      state = newGame(next); chapterSession = captureChapter(state); itemOrder = [];
    } else {
      // Keep the last drawable board until the author restores the definitions
      // or explicitly requests a new checkpoint from the edited manuscript.
      if (state.visited.some(chapter => !next.chapters[chapter]) || Object.keys(state.tokens).some(id => !next.items[id])) {
        pausedDraft = next;
        return;
      }
      // Temporarily hiding a popup in the editor must not dismiss it. An
      // actual game action (including dismissal) replaces the action list.
      if (openReadings?.actions !== state.actions) {
        openReadings = {story, pending: state.pending, actions: state.actions};
      }
    }
    story = next;
    pausedDraft = undefined;
    if (storyStarted && openReadings) {
      state = {...state, pending: previewNotices(openReadings.story, next, openReadings.pending, chapterIntroduction)};
    }
    function redraw() {
      render(false, false);
      if (storyStarted) refreshDialog();
    }
    redraw();
    const prepared = itemArtwork.prepare(storyStarted ? currentArtwork(story, state) : coverArtwork(story), asset);
    if (prepared) void prepared.then(() => {
      if (!signal.aborted && story === next && authoring?.text === text) redraw();
    });
  }
  function setScroll(left: number) {
    const viewport = app.querySelector<HTMLElement>('.viewport');
    if (viewport) { viewport.scrollLeft = left; expectedScroll = viewport.scrollLeft; }
    goalContrast.schedule();
  }
  function scrollToCurrentChapter() { setScroll(Math.max(0, (state.visited.length - 1) * app.clientWidth)); }

  let movingPanels: HTMLElement[] = [];
  function clearChapterMotion() {
    const viewport = surface.querySelector<HTMLElement>('.viewport');
    viewport?.classList.remove('chapter-motion', 'chapter-carry');
    app.style.removeProperty('--chapter-motion-inset');
    viewport?.style.removeProperty('--chapter-carry-clip');
    for (const panel of movingPanels) clearMovingPanel(panel);
    movingPanels = [];
  }
  function clearMovingPanel(panel: HTMLElement) {
    panel.classList.remove('chapter-motion-panel');
    panel.style.removeProperty('translate');
    panel.style.removeProperty('--chapter-items-left');
    panel.style.removeProperty('--chapter-items-right');
  }
  function chapterWidth(position: number) {
    const chapter = state.visited[Math.max(0, Math.min(state.visited.length - 1, position))];
    return boardGeometry(chapter).width;
  }
  function chapterTravel(from: number, to: number) {
    return (chapterWidth(from) + chapterWidth(to)) / 2;
  }
  function chapterFrameWidth(position: number) {
    const from = Math.floor(position), to = Math.ceil(position);
    const outgoing = chapterWidth(from);
    return outgoing + (chapterWidth(to) - outgoing) * (position - from);
  }
  function positionChapterMotion(position: number, carrying = false) {
    const viewport = surface.querySelector<HTMLElement>('.viewport')!;
    const width = app.clientWidth;
    setScroll(position * width);
    const from = Math.floor(position), to = Math.ceil(position);
    const outgoingWidth = chapterWidth(from), incomingWidth = chapterWidth(to);
    // The reading belongs to the chapter on the right, whether entering or leaving.
    const anchor = chapterSlide?.outgoingReading ?? chapterSlide?.to ?? (boardPress?.reading ? boardPress.index : undefined);
    if (anchor !== undefined && !dialogLayer.hidden) {
      const destinationWidth = anchor === to ? incomingWidth : chapterWidth(anchor);
      const remaining = anchor - position;
      const travel = (outgoingWidth + destinationWidth) / 2;
      const shift = travel === width ? anchor * width - expectedScroll : remaining * travel;
      dialogLayer.style.translate = `${shift}px`;
      // On wide screens start at the artwork seam and reveal the side margins
      // as the reading settles into its full-screen position.
      if (travel < width) {
        const left = Math.min((width - destinationWidth) / 2, remaining * (width - travel));
        const right = shift + remaining * (width - outgoingWidth) / 2;
        dialogLayer.style.clipPath = `inset(0 ${right}px 0 ${left}px)`;
      } else dialogLayer.style.removeProperty('clip-path');
    }
    if (outgoingWidth >= width && incomingWidth >= width) { clearChapterMotion(); return; }

    // Bring art edges together while keeping the logical viewport slots.
    const distance = (outgoingWidth + incomingWidth) / 2;
    const inset = (width - chapterFrameWidth(position)) / 2;
    const panels: HTMLElement[] = [];
    for (const index of new Set([from, to])) {
      const chapter = state.visited[index];
      const shift = (index - position) * distance;
      const offset = expectedScroll - index * width + shift;
      for (const panel of viewport.querySelectorAll<HTMLElement>(`.scene-page[data-chapter="${chapter}"], .chapter-panel[data-chapter="${chapter}"]`)) {
        panel.style.translate = `${offset}px`;
        panel.classList.add('chapter-motion-panel');
        if (carrying && panel.matches('.chapter-panel')) {
          const geometry = boardGeometry(chapter), left = geometry.left + shift;
          // Express the frame's cut in the board's unscaled coordinates.
          panel.style.setProperty('--chapter-items-left', `${Math.max(0, inset - left) / geometry.scale}px`);
          panel.style.setProperty('--chapter-items-right', `${Math.max(0, left + geometry.width - (width - inset)) / geometry.scale}px`);
        }
        panels.push(panel);
      }
    }
    for (const panel of movingPanels) {
      if (!panels.includes(panel)) clearMovingPanel(panel);
    }
    movingPanels = panels;
    app.style.setProperty('--chapter-motion-inset', `${inset}px`);
    viewport.classList.add('chapter-motion');
    viewport.classList.toggle('chapter-carry', carrying);
    if (carrying) {
      // Clip the scenery without clipping the item held under the pointer.
      const left = expectedScroll + inset, right = viewport.scrollWidth - expectedScroll - width + inset;
      viewport.style.setProperty('--chapter-carry-clip', `inset(0 ${right}px 0 ${left}px)`);
    }
  }

  function resetReadingPosition() {
    dialogLayer.style.removeProperty('translate');
    dialogLayer.style.removeProperty('clip-path');
  }
  function finishChapterSlide(arrive = true) {
    const slide = chapterSlide;
    if (!slide) return;
    cancelAnimationFrame(slide.frame); chapterSlide = undefined;
    resetReadingPosition();
    clearChapterMotion();
    if (slide.outgoingReading !== undefined) {
      dialogLayer.inert = false;
      discovery.reset();
      closeDialog();
    }
    surface.inert = !!dialogContext || !!pendingArtwork;
    surface.classList.remove('chapter-sliding');
    if (arrive && state === slide.state && story === slide.story) {
      setScroll(slide.to * app.clientWidth); showPending(); save();
      scheduleTutorialUpdate();
    }
  }
  function animateChapterSlide() {
    const slide = chapterSlide;
    if (!slide) return;
    surface.inert = true; surface.classList.add('chapter-sliding');
    positionChapterMotion(slide.position);
    slide.started = performance.now();
    const tick = (now: number) => {
      if (chapterSlide !== slide) return;
      if (state !== slide.state || story !== slide.story) { finishChapterSlide(false); return; }
      const progress = Math.min(1, (now - slide.started) / 350);
      if (progress === 1 || reducedMotion.matches || document.hidden) { finishChapterSlide(); return; }
      const eased = progress * progress * (3 - 2 * progress);
      slide.position = slide.from + (slide.to - slide.from) * eased;
      positionChapterMotion(slide.position);
      slide.frame = requestAnimationFrame(tick);
    };
    slide.frame = requestAnimationFrame(tick);
  }
  function browseChapter(position: number, outgoingReading?: number) {
    const to = Math.max(0, Math.min(state.visited.length - 1, position));
    const from = expectedScroll / app.clientWidth;
    if (outgoingReading !== undefined) {
      if (dialogContext?.kind === 'pending' || pendingEndingOpen()) acknowledgeReading();
      dialogLayer.inert = true;
    }
    chapterSlide = {state, story, from, to, position:from, started:0, frame:0, outgoingReading};
    if (reducedMotion.matches || from === to) { finishChapterSlide(); return; }
    animateChapterSlide();
    save();
  }
  function swipeChapter(position: number, from?: number) {
    if (position === state.visited.length && chapterComplete(story, state) && !state.completed) {
      commit({type:'advance'}, {swipeFrom:from});
    } else browseChapter(position);
  }
  reducedMotion.addEventListener('change', () => { if (reducedMotion.matches) { landGoals?.(); finishChapterSlide(); } }, {signal});
  document.addEventListener('visibilitychange', () => { if (document.hidden) { landGoals?.(); finishChapterSlide(); } }, {signal});

  function updateHomeScreenIdentity(parsed: Story) {
    const startURL = new URL(options?.url ?? location.href);
    const storyPath = startURL.searchParams.get('story');
    startURL.search = storyPath === null ? '' : storyQuery(storyPath);
    startURL.hash = '';
    setHomeScreenIdentity({
      name: parsed.title, icon: parsed.titleImages?.[0] && asset(parsed.titleImages[0].url),
      id: documentURL, startURL: startURL.href, scope: new URL('./', catalogueURL).href, themeColor: '#172830',
    });
  }
  async function start() {
    starting = true;
    entryResume = undefined;
    surface.replaceChildren();
    let loading: number | undefined;
    const showDelayedLoading = () => window.setTimeout(() => {
      const status = document.createElement('div');
      status.className = 'story-entry-loading';
      status.setAttribute('role', 'status');
      status.innerHTML = '<span class="sr-only">Loading story…</span>';
      surface.append(status);
    }, 240);
    if (options && loadFailed) loading = showDelayedLoading();
    if (options) signal.addEventListener('abort', () => clearTimeout(loading), {once:true});
    document.documentElement.classList.remove('story-entry-bootstrap');
    try {
      documentURL = resolveStoryURL(options?.url ?? location.href);
      storyID = documentURL;
      progress = undefined; run = undefined;
      const {fromCarousel, modality, skipCover, resumeEntry, activation} = entryContext ??= options
        ? {fromCarousel:true, modality:options.modality, skipCover:true, activation:options.activation}
        : readCarouselLaunch(documentURL, catalogueURL);
      if (!options) {
        if (skipCover) loading = showDelayedLoading();
        else surface.innerHTML = '<p class="story-loading" role="status">Loading story…</p>';
      }
      tutorialProgress = new TutorialProgress({manuscript: documentURL, catalogue: catalogueURL.href, fromCarousel},
        error => {tutorialSaveError = error; renderSaveError();});
      if (modality) tutorialOverlay.modality(modality);
      const drafts = options?.drafts.get(documentURL) ?? new DraftStore(documentURL);
      const document = await loadStoryDocument(documentURL, drafts, (url, init) => fetch(url, {...init, signal}));
      if (signal.aborted || leaving) return;
      manuscriptBaseURL = document.assetBaseURL;
      createAuthoring = () => new AuthoringSession(document, drafts, workspace, {
        onText: schedulePreview, onLayout: layoutChanged, onDraft: updateEditingIndicators,
        currentChapterLine: () => {
          flushPreview();
          return (pausedDraft ?? story).chapters[state.chapter]?.source.line;
        },
        onCheckpoint: line => {
          flushPreview();
          const index = (pausedDraft ?? story).chapters.findIndex(chapter => chapter.source.line === line);
          if (index >= 0) jumpToCheckpoint(index);
        },
      });
      previewText = document.text; previewing = document.edited;
      const parsed = parse(previewText);
      // Partial manuscripts are useful in the developer editor. Never run save recovery
      // or commit a synthetic preview over a published game.
      if (!previewing && (!parsed.chapters.length || parsed.diagnostics.some(d=>d.severity==='error'))) {
        if (!browserDebugAvailable() || localStorage.getItem(key())!==null) {
          throw new Error('The story could not be read. Try again after the manuscript has been corrected.');
        }
        previewing=true;
      }
      story = previewing ? recoverPreviewStory(parsed) : parsed;
      identity = parsed;
      if (committed) updateHomeScreenIdentity(parsed);
      state = newGame(story); chapterSession = captureChapter(state);
      let loaded=false, savedView:View|undefined;
      if (!previewing) {
        progress = new Progress(key(),documentURL,fingerprint(previewText));
        const restored=progress.load(story);
        if (restored) {
          loaded=true; savedView=restored.view;
          installRun(restored.run,savedView);
          if (activation==='swipe-start' || activation==='swipe-continue') {
            entryResume=restoreCarouselResume(savedView.carouselResume,state.pending[0]?.key,state.visited);
          }
        }
      }
      storyStarted = loaded || !!skipCover || !!resumeEntry;
      if (!loaded) encyclopediaHistory = {};
      // An explicit carousel launch opens the introduction and skips unread
      // discoveries. Record dismissals so the old wonders stay gone on replay.
      if (activation === 'tap') {
        while (state.pending[0]?.kind === 'wonder') dismissNotice();
      }
      showEntryIntroduction = activation === 'tap' || activation === 'swipe-start';
      const omitIntroduction = !entryResume && activation === 'swipe-continue' && state.pending[0]?.kind === 'chapter';
      const visibleState = omitIntroduction ? {...state, pending:state.pending.slice(1)} : state;
      const entryProse = entryResume?.kind === 'chapter' ? chapterIntroduction(entryResume.chapter) : entryResume?.kind === 'entry' ||
        (!entryResume && showEntryIntroduction && state.pending[0]?.kind !== 'chapter') ? chapterIntroduction() : '';
      const paths = storyStarted ? [...currentArtwork(story, visibleState), ...readingImages(entryProse)] : coverArtwork(story);
      const resumeChapter=entryResume?.kind==='chapter' ? entryResume.chapter :
        savedView && activation!=='tap' ? state.visited[Math.round(savedView.chapterView)] : undefined;
      if (resumeChapter!==undefined && resumeChapter!==state.chapter) paths.push(...boardArtwork(story,state,resumeChapter));
      if (run) paths.push(...layoutArtwork(run));
      // Fetch the story and its art in parallel with the fonts. Measure the
      // first board only after the typeface is final, including on direct links.
      await Promise.all([itemArtwork.prepare(paths, asset), playerFontsReady]);
      if (signal.aborted || leaving) return;
      starting = false; loadFailed = false;
      clearTimeout(loading);
      if (loaded) renderRestored(!omitIntroduction && !skipCover);
      else {
        render(true,!omitIntroduction);
        if (storyStarted) recordOpening();
      }
      if (omitIntroduction) {
        if (previewing) chapterSession = captureChapter(state, itemOrder);
        dismissNotice();
      }
      if (entryResume?.kind==='chapter') setScroll(state.visited.indexOf(entryResume.chapter)*app.clientWidth);
      else if (!savedView || activation==='tap' || (fromCarousel && state.completed && !entryResume)) scrollToCurrentChapter();
      else setScroll(savedView.chapterView * app.clientWidth);
      previewEntryReading();
      if (options) {
        if (committed) persistEntry();
        if (entranceSettled) finishEntry();
        return;
      }
      if (!entryShown) showPending();
      if (storyStarted && !previewing) recordStoryEntry(catalogueURL.href);
      save();
      finishCarouselLaunch();
      checkText(parsed, previewText);
      prepareStoryDebug();
      if (loaded) {
        const source = story;
        const scrollback = itemArtwork.prepare(scrollbackArtwork(story, state), asset);
        if (scrollback) void scrollback.then(() => { if (!signal.aborted && story === source) render(false, false); });
      }
    } catch (error) {
      if (signal.aborted || leaving) return;
      clearTimeout(loading);
      loadFailed = true;
      starting = false;
      surface.innerHTML = `<div class="load-error"><h1>Story could not be loaded</h1><p>${escape((error as Error).message)}</p><button data-command="retry">Try again</button>${progress?.canReplace ? '<button data-command="confirm-reset-story">Restart story…</button>' : ''}</div>`;
    }
  }
  function previewEntryReading() {
    if (starting || loadFailed || entryShown || leaving || (!entryResume && !showEntryIntroduction)) return;
    entryShown = true;
    if (!entryResume || entryResume.kind === 'entry') showChapterEntry(true);
    else if (entryResume.kind === 'pending') showPending(true);
    else if (entryResume.kind === 'chapter') showChapterReading(entryResume.chapter);
    const readingScroll = readingScrollContainer();
    if (readingScroll && entryResume && entryResume.kind !== 'board') readingScroll.scrollTop = entryResume.scrollTop;
  }
  function persistEntry() {
    if (starting || loadFailed) return;
    if (storyStarted && !previewing) recordStoryEntry(catalogueURL.href);
    if (identity) updateHomeScreenIdentity(identity);
    save();
    finishCarouselLaunch();
  }
  function commitEntry() {
    committed = true;
    persistEntry();
  }
  function finishEntry() {
    entranceSettled = true;
    if (starting || loadFailed) return;
    previewEntryReading();
    if (!entryShown) showPending();
    surface.inert = !!dialogContext;
    prepareStoryDebug();
  }
  function readingScrollContainer() {
    return dialogLayer.querySelector<HTMLElement>('dialog:is(.intertitle,.wonder) .reading-text') ?? dialogLayer.querySelector('dialog');
  }
  function captureCarouselResume(): CarouselResume | undefined {
    const kind = dialogContext?.kind;
    // A swipe away from a restart question resumes the reading it replaced.
    const scrollTop = dialogContext?.kind === 'confirm' ? dialogContext.scrollTop : readingScrollContainer()?.scrollTop ?? 0;
    if ((kind === 'pending' || pendingEndingOpen()) && state.pending[0]) return {kind:'pending', key:state.pending[0].key, scrollTop};
    if (kind === 'entry') return {kind, scrollTop};
    if (dialogContext?.kind === 'chapter' || dialogContext?.kind === 'confirm') return {kind:'chapter', chapter:dialogContext.chapter, scrollTop};
    if (!kind) return state.pending[0] ? {kind:'pending', key:state.pending[0].key, scrollTop:0} : {kind:'board'};
  }
  function goHome(cause: 'swipe' | 'home', offset = 0) {
    if (leaving) return;
    selectStory(catalogueURL, carouselStoryPath(catalogueURL, documentURL));
    if (!starting && !loadFailed) {
      flushPreview();
      finishChapterSlide();
      if (cause === 'swipe' && wonderOpen()) {
        // Leave the visible reading on the departing board, but resume after it.
        acknowledgeReading();
        carouselResume = state.pending[0] ? {kind:'pending', key:state.pending[0].key, scrollTop:0} : {kind:'board'};
      } else if (cause === 'home' && pendingEndingOpen()) {
        dismissNotice();
        carouselResume = {kind:'board'};
      } else carouselResume = captureCarouselResume();
      if (cause === 'swipe' && dialogContext) dialogLayer.inert = true;
      else closeDialog();
      save();
    }
    leaving = true;
    if (options) options.home();
    else {
      dialogLayer.style.removeProperty('transform');
      if (!leaveForCatalogue(app, surface, catalogueURL.href, offset)) location.assign(catalogueURL.href);
    }
  }
  function closeDialog() {
    cancelReadingDrag();
    bookSwipe.cancel();
    discovery.giveBack();
    readingContrast.stop();
    const editing = document.activeElement?.closest('.story-editor');
    if (dialogContext?.kind === 'encyclopedia') encyclopediaScroll = dialogLayer.querySelector('.encyclopedia-list')?.scrollTop ?? 0;
    bookResize.disconnect();
    chapterFooterResize.disconnect();
    dialogLayer.querySelector('dialog')?.remove(); dialogLayer.hidden = true; surface.inert = !!chapterSlide || !entranceSettled && committed && !starting; dialogContext = undefined;
    if (!editing && dialogOpener?.isConnected) dialogOpener.focus({ preventScroll: true });
    dialogOpener = undefined;
    updateTutorial();
  }
  function modal(content: string, kind = 'ordinary', context: DialogContext = { kind: 'error' }) {
    cancelReadingDrag();
    bookSwipe.cancel();
    landGoals?.();
    feedback.clear();
    let dialog = dialogLayer.querySelector('dialog');
    const focused = document.activeElement as HTMLElement | null;
    const changing = dialogContext?.kind !== context.kind;
    if (!dialog) { dialogOpener = focused ?? undefined; dialog = document.createElement('dialog'); dialog.addEventListener('cancel', event => { event.preventDefault(); escapeDialog(); }); dialogLayer.append(dialog); }
    if (dialogContext?.kind === 'encyclopedia') encyclopediaScroll = dialog.querySelector('.encyclopedia-list')?.scrollTop ?? 0;
    if (kind !== 'wonder') discovery.giveBack();
    dialog.className = kind;
    if (context.kind === 'encyclopedia' && story.dialogs) {
      dialog.classList.add('story-dialog-texture');
      dialog.style.setProperty('--story-dialog-image', `url(${JSON.stringify(asset(story.dialogs))})`);
    } else dialog.style.removeProperty('--story-dialog-image');
    const scroll = readingScrollContainer()?.scrollTop ?? 0;
    reconcile(dialog, content);
    prepareEmphasis(dialog);
    dialogContext = context; dialogLayer.hidden = false; surface.inert = true;
    // Sample before the first paint, including when the destination is still offscreen.
    const scene = dialog.querySelector('.intro-goals') && readingScene();
    if (scene) goalContrast.prepare(scene);
    syncReadingInk();
    updateTutorial();
    if (!dialog.open) {
      // WebKit defers show()'s native focus scroll until layout. Suppress that
      // initial focus; the explicit preventScroll focus below owns it instead.
      dialog.inert = true;
      dialog.show();
      dialog.inert = false;
    }
    // New readings start at the top; live updates retain the reader's position.
    const scroller = readingScrollContainer();
    if (scroller) scroller.scrollTop = changing ? 0 : scroll;
    const question = dialog.querySelector('.restart-question');
    dialog.setAttribute('aria-label', question?.textContent || (context.kind === 'encyclopedia' ? 'Encyclopedia' : 'Story reading'));
    if (question) dialog.setAttribute('aria-describedby', 'restart-warning');
    else dialog.removeAttribute('aria-describedby');
    if (context.kind === 'encyclopedia') {
      bookResize.observe(app); syncBookLayout();
      const list = dialog.querySelector('.encyclopedia-list'); if (list) list.scrollTop = encyclopediaScroll;
    } else bookResize.disconnect();
    chapterFooterResize.disconnect();
    const footer = dialog.querySelector<HTMLElement>('.chapter-actions');
    if (footer) {
      fitChapterFooter(footer);
      chapterFooterResize.observe(footer);
      for (const control of footer.children) chapterFooterResize.observe(control);
    }
    if (kind === 'wonder') borrowDiscovery();
    readingContrast.start(dialog);
    if (focused?.closest('.story-editor')) focused.focus({ preventScroll: true });
    else if (committed && (changing || !focused?.isConnected)) dialog.querySelector<HTMLElement>(kind === 'wonder' ? 'button[data-command="dismiss"]' : context.kind === 'chapter' ? '.reading-close' : 'button, a[href]')?.focus({ preventScroll: true });
    return dialog;
  }
  function popupIcon(paths: string) {
    return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths}</svg>`;
  }
  const popupRestartIcon = popupIcon('<path d="M3.5 10a8.6 8.6 0 1 1 1.7 7.4"/><path d="M3 4.4v6.1h6.1"/>');
  const popupBookIcon = popupIcon('<path d="M2 4q5-2 10 1.5Q17 2 22 4v15q-5-2-10 1-5-3-10-1zM12 5.5V20M5 8q2-.2 4 1m6 0q2-1.2 4-1M5 12q2-.3 4 1m6 0q2-1.3 4-1"/>');
  const encyclopediaLabel = `<span class="chapter-book-icon popup-action-icon" aria-hidden="true">${popupBookIcon}</span><span class="chapter-book-label popup-action-label">Encyclopedia</span>`;
  function popupHome() {
    return entryContext?.fromCarousel
      ? `<a class="popup-home" href="${escape(catalogueURL.href)}">${storyEntryArrow}<span class="popup-action-label">Stories</span></a>`
      : '';
  }
  // The first ending is a queued chapter notice. Reopening Goals has no notice to consume.
  function pendingEndingOpen() {
    return (dialogContext?.kind === 'chapter' || dialogContext?.kind === 'confirm') && dialogContext.chapter === state.chapter &&
      state.completed && state.pending[0]?.kind === 'chapter';
  }
  function acknowledgeEnding() {
    if (!pendingEndingOpen()) return;
    dismissNotice();
    if (chapterSlide) chapterSlide.state = state;
  }
  function wonderOpen() { return dialogContext?.kind === 'pending' && state.pending[0]?.kind === 'wonder'; }
  function wonderTile() {
    const id = state.pending[0]?.item;
    // Only movable, illustrated pieces are rendered as .thing.icon-thing.
    // A movable piece parked at a hotspot still has its own tile.
    const piece = id && tile(id);
    return piece && piece.matches('.thing.icon-thing') ? piece : undefined;
  }
  function borrowDiscovery() {
    const piece = wonderTile(), slot = dialogLayer.querySelector<HTMLElement>('.wonder .icon-stack');
    if (piece && slot) discovery.borrow(piece, slot);
    else discovery.reset();
  }
  function readingBand(content: string, actions = '') {
    const backing = '<canvas class="reading-backdrop" aria-hidden="true"></canvas>';
    return `<div class="reading-band">${backing}${content}</div>` +
      (actions ? `<div class="reading-footer">${backing}${actions}</div>` : '');
  }
  function pendingContent() {
    const notice = state.pending[0];
    if (!notice) return '';
    if (notice.kind === 'chapter') return chapterEntryContent(notice.markdown, 'dismiss');
    const id = notice.item;
    const text = browserItemText(notice.markdown);
    const icon = readingImages(text).length ? '' : wonderTile()?.querySelector('.icon-stack')?.outerHTML ?? '';
    const bookLink = id && hasEncyclopediaExtension(story, state, id, notice.key)
      ? `<a class="wonder-book-link" href="#encyclopedia-detail" data-command="wonder-entry">${encyclopediaLabel}</a>` : '';
    const actions = bookLink ? `<div class="wonder-actions">${bookLink}</div>` : '';
    return readingBand(closeButton('dismiss') + icon + readingBody(text, asset) + actions);
  }
  function chapterIntroduction(chapter = state.chapter) {
    const visit = chapter === state.chapter ? chapterSession : chapterVisit(chapter);
    return chapterText(story, visit.entry, chapter, visit.combinations > 0);
  }
  function chapterEntryContent(text: string, command: 'dismiss' | 'close') {
    const body = text.trim() ? readingBody(text, asset) : `<h1>${escape(story.chapters[state.chapter].name)}</h1>`;
    return `<div class="opening-band">${body}${openingGoals(displayedGoals(story, state))}</div>${readingAction('Begin', command)}`;
  }
  function showChapterEntry(duringEntrance = false) {
    if (state.pending[0]?.kind === 'chapter') { showPending(duringEntrance); return; }
    if (state.completed) { showChapterReading(state.chapter); return; }
    // Re-reading an introduction is presentation only. Do not dismiss an
    // already queued discovery or add a synthetic action to the save history.
    modal(chapterEntryContent(chapterIntroduction(), 'close'), 'intertitle', { kind: 'entry' });
  }
  function showPending(duringEntrance = false) {
    if ((!entranceSettled && !duringEntrance) || !storyStarted || dialogContext || !state?.pending.length) return;
    if (drag || (chapterSlide && state.pending[0].kind !== 'chapter')) return;
    openPendingReading();
  }
  function openPendingReading() {
    const notice = state.pending[0];
    if (notice.kind === 'chapter' && state.completed) { showChapterReading(state.chapter); return; }
    if (notice.kind === 'wonder') goalPulses.wonder(notice.key);
    modal(pendingContent(), notice.kind === 'wonder' ? 'wonder' : 'intertitle', { kind: 'pending' });
    if (notice.kind === 'wonder') encyclopediaHistory.wonder = notice.item;
  }
  function goalsForChapter(chapter: number) {
    const departure = chapter === state.chapter ? undefined : run?.visits.get(chapter)?.departure;
    return displayedGoals(story, departure ? {...state, achieved:departure} : state, chapter);
  }
  function chapterContent(chapter: number) {
    // On arrival the new chapter session is recorded after its first render.
    const notice = state.pending[0];
    const text = chapter === state.chapter && notice?.kind === 'chapter' ? notice.markdown : chapterIntroduction(chapter);
    const encyclopedia = encyclopediaEntries(story, state).length
      ? `<button class="chapter-encyclopedia" data-command="encyclopedia">${encyclopediaLabel}</button>`
      : '';
    const restart = `<div class="restart-control">
      <button class="recovery-action" data-command="restart-options" aria-expanded="false" aria-controls="restart-options"><span class="popup-action-icon" aria-hidden="true">${popupRestartIcon}</span><span class="popup-action-label">Restart</span></button>
      <div id="restart-options" class="restart-options" role="group" aria-label="Restart options">
        <button data-command="reset-chapter" ${previewing && chapter!==state.chapter ? 'disabled' : ''}>${chapter === state.chapter ? 'Restart chapter' : 'Restart from this chapter...'}</button>
        <button data-command="confirm-reset-story">Restart story...</button>
      </div></div>`;
    return readingBand(readingClose + readingBody(text, asset) + openingGoals(goalsForChapter(chapter), true),
      `<div class="chapter-actions">${restart}${popupHome()}${encyclopedia}</div>`);
  }
  function closeRestartOptions(restoreFocus = false) {
    const trigger = dialogLayer.querySelector<HTMLButtonElement>('.recovery-action[aria-expanded="true"]');
    if (!trigger) return false;
    trigger.setAttribute('aria-expanded', 'false');
    if (restoreFocus) trigger.focus({preventScroll:true});
    return true;
  }
  function dismissOutsideRestart(event: Event) {
    if (event.target instanceof Element && event.target.closest('.restart-control')) return;
    if (closeRestartOptions() && event.type === 'pointerdown' && isReadingSurface(event.target)) {
      // The first tap outside the menu dismisses just the restart choices.
      event.stopPropagation();
    }
  }
  dialogLayer.addEventListener('mousedown', event => {
    const choice = event.target instanceof Element && event.target.closest<HTMLButtonElement>('.restart-options button');
    if (choice && event.button === 0) {
      // WebKit otherwise focuses the dialog and hides the choice before its click.
      event.preventDefault();
      choice.focus({preventScroll:true});
    }
  }, {signal});
  for (const type of ['pointerdown', 'focusin', 'wheel', 'scroll']) {
    document.addEventListener(type, dismissOutsideRestart, {capture:true, passive:true, signal});
  }
  window.addEventListener('blur', () => closeRestartOptions(), {signal});
  function fitChapterFooter(footer: HTMLElement) {
    // Measure the natural one-line controls with their glyphs, even if the
    // previous narrower layout hid the labels. The row itself stays full-width.
    footer.classList.remove('icons-only');
    const controls = [...footer.children];
    const gap = parseFloat(getComputedStyle(footer).columnGap) || 0;
    const natural = controls.reduce((sum, node) => sum + measuredRect(node).width, 0) + gap * (controls.length - 1);
    footer.classList.toggle('icons-only', natural > measuredRect(footer).width + .01);
  }
  const chapterFooterResize = new ResizeObserver(entries => {
    const footer = entries[0]?.target.closest<HTMLElement>('.chapter-actions');
    if (footer) fitChapterFooter(footer);
  });
  void document.fonts.ready.then(() => {
    const footer = dialogLayer.querySelector<HTMLElement>('.chapter-actions');
    if (footer) fitChapterFooter(footer);
  });
  function canReadChapter(chapter: number) {
    return state.visited.includes(chapter) && !!story.chapters[chapter];
  }
  function showChapterReading(chapter: number, scrollTop?: number) {
    if (!canReadChapter(chapter)) { closeDialog(); return; }
    modal(chapterContent(chapter), 'intertitle chapter-popup', {kind:'chapter', chapter});
    const scroller = readingScrollContainer();
    if (scroller && scrollTop !== undefined) scroller.scrollTop = scrollTop;
  }
  function cancelRestart() {
    if (dialogContext?.kind !== 'confirm') return;
    if (loadFailed) closeDialog();
    else showChapterReading(dialogContext.chapter, dialogContext.scrollTop);
  }
  function confirmRestart(restart: 'chapter' | 'story' = 'story') {
    if (!loadFailed && dialogContext?.kind !== 'chapter') return;
    const chapter = dialogContext?.kind === 'chapter' ? dialogContext.chapter : state.chapter;
    const context: DialogContext = {kind:'confirm', chapter, restart, scrollTop:readingScrollContainer()?.scrollTop ?? 0};
    const wholeStory = restart === 'story';
    const question = wholeStory ? 'Restart this story?' : 'Restart from this chapter?';
    const loss = wholeStory ? 'You’ll lose all your progress in this story.' : 'You’ll lose your work in this chapter and all later chapters.';
    const message = `<div class="reading-text"><h1 class="restart-question">${question}</h1>
      <div id="restart-warning"><p>${loss}</p><p>This cannot be undone.</p></div></div>`;
    const actions = `<div class="dialog-actions">
      <button data-command="cancel-restart">Cancel</button>
      <button class="danger" data-command="${wholeStory ? 'reset-story' : 'restart-from-chapter'}"
        aria-label="${wholeStory ? 'Restart story' : 'Restart from this chapter'}">Restart</button></div>`;
    modal(readingBand(message + actions), 'intertitle restart-confirm', context);
  }
  const bookSwipe = new BookSwipe(dialogLayer,
    () => dialogContext?.kind === 'encyclopedia' ? bookIsSpread() ? 'spread' : dialogContext.detail ? 'detail' : 'index' : undefined,
    detail => { flushPreview(); if (dialogContext?.kind === 'encyclopedia' && dialogContext.item) openEncyclopedia(dialogContext.item, detail); },
    () => { flushPreview(); if (dialogContext?.kind === 'encyclopedia') dismissReading(); }, signal);
  const bookResize = new ResizeObserver(() => { bookSwipe.cancel(); syncBookLayout(); });
  function bookIsSpread() {
    const dialog = dialogLayer.querySelector('dialog');
    return !!dialog && getComputedStyle(dialog).getPropertyValue('--book-spread').trim() === '1';
  }
  function syncBookLayout() {
    if (dialogContext?.kind !== 'encyclopedia') return;
    const dialog = dialogLayer.querySelector<HTMLElement>('dialog')!;
    const detail = !!dialogContext.detail, spread = bookIsSpread();
    let moveFocus = false;
    for (const [selector, hidden] of [['.encyclopedia-index [data-command="close"]', spread], ['[data-command="encyclopedia-back"]', spread || !dialogContext.item]] as const) {
      const control = dialog.querySelector<HTMLElement>(selector)!;
      moveFocus ||= hidden && control.contains(document.activeElement);
      control.hidden = hidden;
    }
    for (const [selector, inactive] of [['.encyclopedia-index', !spread && detail], ['.encyclopedia-detail', !spread && !detail]] as const) {
      const pane = dialog.querySelector<HTMLElement>(selector)!;
      moveFocus ||= inactive && pane.contains(document.activeElement);
      pane.inert = inactive;
      pane.setAttribute('aria-hidden', String(inactive));
    }
    if (moveFocus) {
      focusBookPage();
    }
  }
  function selectedEncyclopediaLink() {
    return dialogLayer.querySelector<HTMLElement>('.encyclopedia-list [aria-current]') ?? dialogLayer.querySelector<HTMLElement>('.encyclopedia-list a');
  }
  function focusBookPage() {
    const detail = dialogContext?.kind === 'encyclopedia' && dialogContext.detail;
    (detail && !bookIsSpread() ? dialogLayer.querySelector<HTMLElement>('[data-command="encyclopedia-back"]') : selectedEncyclopediaLink())?.focus({ preventScroll: true });
  }
  function revealEncyclopediaSelection() {
    const link = selectedEncyclopediaLink(), list = dialogLayer.querySelector('.encyclopedia-list');
    if (!link || !list) return;
    // Scroll only the list: scrollIntoView can also shift the clipped page track.
    const row = measuredRect(link), bounds = measuredRect(list);
    if (row.top < bounds.top) list.scrollTop += row.top - bounds.top;
    else if (row.bottom > bounds.bottom) list.scrollTop += row.bottom - bounds.bottom;
  }
  function openEncyclopedia(item?: string, detail = false, focus = true) {
    const editing = !!document.activeElement?.closest('.story-editor');
    const previous = dialogContext?.kind === 'encyclopedia' ? dialogContext : undefined;
    const entries = encyclopediaEntries(story, state);
    if (!entries.length) { dismissReading(); return; }
    item = [item, encyclopediaHistory.wonder, encyclopediaHistory.selected].find(id => entries.some(entry => entry.id === id)) ?? entries[0].id;
    const reading = dialogLayer.querySelector('.encyclopedia-reading'), scroll = previous?.item === item ? reading?.scrollTop ?? 0 : 0;
    const chapter = dialogContext?.kind === 'chapter' ? dialogContext.chapter : previous?.chapter;
    const context: DialogContext = {kind:'encyclopedia', chapter, item, detail};
    modal(encyclopediaBook(story, state, item, detail, asset), 'encyclopedia', context);
    const nextReading = dialogLayer.querySelector('.encyclopedia-reading'); if (nextReading) nextReading.scrollTop = scroll;
    if (!previous) revealEncyclopediaSelection();
    if (focus && !editing) focusBookPage();
    if (focus) {
      if (detail || bookIsSpread()) encyclopediaHistory.selected = item;
      save();
    }
  }
  function backToEncyclopediaIndex() {
    if (dialogContext?.kind === 'encyclopedia') openEncyclopedia(dialogContext.item, false);
  }
  function dismissReading() {
    landGoals?.();
    acknowledgeEnding();
    moveGoals('board');
    closeDialog(); showPending(); save();
  }
  function read(id: string) {
    flushPreview();
    if (!browserReadings(story, state, id).some(reading => reading.encyclopedia.trim())) return false;
    if (!previewing) tutorialProgress?.finish('encyclopediaDone');
    openEncyclopedia(id, true);
    return true;
  }
  function prepareStoryDebug() {
    if (starting || loadFailed || !entranceSettled || !committed) return;
    const available = browserDebugAvailable();
    if (available && !authoring) {
      authoring = createAuthoring?.();
    } else if (!available) mobileDebug.close();
    authoring?.setAvailable(available && desktopDebug.matches);
    options?.onDebugReady();
    updateEditingIndicators();
  }
  function toggleDebugPanel() {
    if (!browserDebugAvailable() || !authoring) return;
    if (desktopDebug.matches) { authoring.toggle(); return; }
    if (mobileDebug.isOpen) { mobileDebug.close(); return; }
    flushPreview(); cancelGesture('debug-panel'); feedback.clear();
    mobileDebug.open((pausedDraft ?? story).chapters.map(chapter => chapter.name), state.chapter);
    updateEditingIndicators();
  }
  window.addEventListener('pageshow', event => {
    if (event.persisted) prepareStoryDebug();
  }, {signal});
  standaloneDisplay.addEventListener('change', prepareStoryDebug, {signal});
  desktopDebug.addEventListener('change', () => {
    mobileDebug.close();
    prepareStoryDebug();
  }, {signal});
  function jumpToCheckpoint(index: number) {
    try {
      cancelArtworkWait();
      flushPreview();
      const source = pausedDraft ?? story;
      const next = checkpoint(source, index);
      const generated = previewing ? undefined : Run.generated(source,next);
      withArtwork([...currentArtwork(source,next),...generated ? layoutArtwork(generated) : []], () => {
        resetGoalView(); cancelGesture('checkpoint'); clearCreationLabels();
        story = source; pausedDraft = undefined;
        carouselResume = undefined; storyStarted = true;
        if (generated) installRun(generated,{chapterView:next.visited.length-1});
        else { state = next; itemOrder = []; chapterLesson = undefined; }
        closeDialog();
        if (previewing) render(true,true,true);
        else { renderRestored(true); scrollToCurrentChapter(); }
        save();
      });
    } catch (error) { modal(`<p>${escape((error as Error).message)}</p><button data-command="close">Close</button>`); }
  }
  function refreshDialog() {
    if (dialogContext?.kind === 'pending') {
      if (state.pending.length) openPendingReading();
      else closeDialog();
    } else if (dialogContext?.kind === 'entry') modal(chapterEntryContent(chapterIntroduction(), 'close'), 'intertitle', dialogContext);
    else if (dialogContext?.kind === 'chapter') showChapterReading(dialogContext.chapter);
    else if (dialogContext?.kind === 'encyclopedia') openEncyclopedia(dialogContext.item, !!dialogContext.detail, false);
    else if (dialogContext?.kind === 'confirm') cancelRestart();
    if (!dialogContext) showPending();
  }
  // Arrival packing works in the untransformed scene. Measuring a scaled client
  // rectangle introduces position-dependent rounding that can break placement ties.
  function layoutSize(element: HTMLElement) {
    const style = getComputedStyle(element);
    return {width: parseFloat(style.width), height: parseFloat(style.height)};
  }
  function chapterItemRects(chapter: number, ...excluded: string[]) {
    return availableTokens(state).filter(t => t.chapter === chapter && !excluded.includes(t.id)).flatMap(t => {
      const element = tile(t.id);
      return element ? [tileRect(element)] : [];
    });
  }
  function authoredPoint(kind: 'place' | 'create', id: string, hotspot: string, chapter: number) {
    const h = fixedPresentation(chapter, hotspot);
    const applies = (point: Placement) => point.item.id === id && matches(state.tokens[id], point.item);
    const creation = kind === 'create' ? h?.creations?.find(applies) : undefined;
    return creation ?? h?.placements?.find(applies);
  }
  function authoredPosition(kind: 'place' | 'create', id: string, hotspot: string | undefined, chapter: number) {
    if (!hotspot) return;
    const point = authoredPoint(kind, id, hotspot, chapter), el = tile(id);
    if (!point || !el) return;
    const geometry = boardGeometry(chapter);
    if (!validCentre(point, geometry.scene.image)) return;
    const centre = scenePoint(point, geometry.scene);
    if (kind === 'place') {
      const location = panel(chapter)?.querySelector<HTMLElement>(`[data-hotspot="${CSS.escape(hotspot)}"]`);
      if (!location) return;
      const rect = chapterHotspotRegion(chapter, hotspot, location);
      if (!containsPoint(rect, centre)) return;
    }
    const board = safeBounds(geometry);
    const bounds = kind === 'create' ? iconNames.creationBounds(el, board) : board;
    const size = layoutSize(el);
    const occupied = chapterItemRects(chapter, id);
    if (kind === 'place') return placeAtCentre(centre, size, occupied, bounds);
    if (placeAtCentre(centre, size, [], bounds)) return placeNearCentre(centre, size, occupied, bounds, board);
  }
  function commit(action: Action, presentation: {pickup?: Pickup; swipeFrom?: number; openWonderEntry?: boolean} = {}) { try {
    if (!committed || pendingArtwork || (chapterSlide && !(action.type === 'dismiss' && dialogContext?.kind === 'pending' && state.pending[0]?.kind === 'chapter'))) return;
    inputTrace?.record('commit:start',{action});
    flushPreview();
    if (action.type === 'move' && action.hotspot) {
      const token = state.tokens[action.item];
      // Apply authored positions on entry; let existing occupants be rearranged.
      if (token?.hotspot !== action.hotspot || token?.chapter !== action.chapter) {
        const position = authoredPosition('place', action.item, action.hotspot, action.chapter);
        if (position) action = {...action, ...position};
      }
    }
    if (isNoopMove(state, action)) { inputTrace?.record('commit:noop',{action}); render(); return; }
    const before = state, previous = state.chapter, next = act(story, state, action);
    const advanceFrom = presentation.swipeFrom ?? expectedScroll / app.clientWidth;
    withArtwork([...currentArtwork(story, next), ...resultArtwork(story, before, action), ...changedArtwork(story, before, next)], () => {
      const receiver=action.type==='combine'&&action.b?state.tokens[action.b]:undefined,receivingTile=receiver?tile(receiver.id):undefined;
      const receivingRect=receiver&&receivingTile?tileRect(receivingTile):undefined;
      const dismissals:State[]=[];
      state = dismissTextOnlyWonders(story,next,dismissals);
      if (previewing) noteChapterAction(chapterSession,action);
      // Dismissing the incoming reading is allowed without interrupting the board.
      if (chapterSlide && action.type === 'dismiss') chapterSlide.state = state;
      inputTrace?.record('commit:applied',{action});
      const born = action.type === 'combine' ? Object.keys(state.tokens).find(id => !before.tokens[id]) : undefined;
      if (chapterLesson?.kind === 'remaining-goals' &&
          story.chapters[0].goals.some(goal => !before.achieved.includes(goal.id) && next.achieved.includes(goal.id))) {
        rememberChapterLesson('explore');
      }
      if (action.type === 'combine') {
        // A fast drop may consume the piece while it is still flying back.
        if (discovery.moving) discovery.reset();
        combinationHaptic();
        if (!previewing && tutorialProgress?.combined() && state.chapter === 0 && !chapterComplete(story, state)) {
          rememberChapterLesson('remaining-goals');
        }
      }
      if (!previewing && completesHotspotTutorial(action)) tutorialProgress?.finish('hotspotDone');
      if (previous !== state.chapter) { chapterLesson = undefined; clearCreationLabels(); }
      if (born) announceCreation(born);
      const wonderItem = presentation.openWonderEntry && before.pending[0]?.item;
      if (wonderItem) openEncyclopedia(wonderItem, true);
      else {
        if (action.type === 'dismiss') moveGoals('board');
        closeDialog();
      }
      if (action.type === 'advance' && previous !== state.chapter && !reducedMotion.matches && !document.hidden) {
        const from = advanceFrom;
        chapterSlide = {state, story, from, to: state.visited.length - 1, position: from, started: 0, frame: 0};
      }
      render(previous !== state.chapter, !born, false, before);
      if (action.type === 'advance') animateChapterSlide();
      if (born) {
        const token=state.tokens[born],element=tile(born);
        if(element){
          const station = action.type === 'combine' ? action.hotspot : undefined;
          const hotspot = station ?? (receiver && isFixed(story, receiver) ? receiver.id : receiver?.hotspot);
          const geometry = boardGeometry(token.chapter);
          const size = layoutSize(element);
          const board = safeBounds(geometry);
          const bounds = iconNames.creationBounds(element, board);
          let position = authoredPosition('create', born, hotspot, token.chapter);
          if (!position && receivingRect && receiver) {
            const survives = state.tokens[receiver.id].status === 'available';
            const items = chapterItemRects(token.chapter, born, receiver.id);
            const otherHotspots = survives ? chapterObstacles(token.chapter, station) : [];
            position = survives && station
              ? placeHotspotCreation(receivingRect, size, {board, bounds, items, otherHotspots})
              : placeCreation(receivingRect, size, !survives, bounds, [...items, ...otherHotspots]);
          }
          if (!position) {
            const centre = hotspot && (!receiver || isFixed(story, receiver))
              ? hotspotCentre(fixedPresentation(token.chapter, hotspot), activeHotspots(story, token.chapter).indexOf(hotspot), geometry.bounds, geometry.scene)
              : undefined;
            position = centre && station && !receiver
              ? placeNearCentre(centre, size, chapterItemRects(token.chapter, born), bounds, board)
              : fitOnBoard(centre ? centre.x - size.width / 2 : token.x, centre ? centre.y - size.height / 2 : token.y, size.width, size.height, bounds);
          }
          token.x=position.x;token.y=position.y;positionTile(element,token);element.classList.add('born');
          scheduleTutorialUpdate();
        }
      }
      // The wonder must leave from the settled creation position.
      if (born) showPending();
      if (!previewing && run) {
        const boundary=action.type==='combine' ? presentation.pickup : undefined;
        // Hidden readings were dismissed before display. The measured placement
        // belongs to the creation, and each dismissal is already an accepted state.
        next.tokens=state.tokens;
        run.record(next,action,boundary);
        for (const dismissed of dismissals) run.record(dismissed,{type:'dismiss'});
        chapterSession=run.session; itemOrder=run.order; scheduleTutorialUpdate();
      }
      if (previous !== state.chapter) authoring?.revealCurrentChapter();
      save();
      inputTrace?.record('commit:finished',{action});
    });
  } catch (error) { inputTrace?.record('commit:error',{message:(error as Error).message,stack:(error as Error).stack}); modal(`<p>${escape((error as Error).message)}</p><button data-command="close">Close</button>`); } }
  function tile(id: string) { return [...app.querySelectorAll<HTMLElement>('[data-item]')].find(el => el.dataset.item === id); }
  function panel(chapter: number) { return app.querySelector<HTMLElement>(`.chapter-panel[data-chapter="${chapter}"]`); }
  function tileRect(element: HTMLElement) {
    return {x: parseFloat(element.style.left) + elementGeometry(element).bounds.x, y: parseFloat(element.style.top), width: element.offsetWidth, height: element.offsetHeight};
  }
  function positionTile(element: HTMLElement, position: {x: number; y: number}) {
    const geometry = elementGeometry(element), {bounds} = geometry;
    const board = safeBounds(geometry);
    const size = layoutSize(element);
    const fitted = fitOnBoard(position.x, position.y, size.width, size.height, board);
    element.style.left = `${fitted.x - bounds.x}px`; element.style.top = `${fitted.y}px`;
    iconNames.position(element, board.width, board.x - bounds.x, board.y);
  }

  /** One viewport per history entry, with independently fitted/cropped scene contents. */
  function panelStyle(geometry: ReturnType<typeof boardGeometry>, position: number) {
    const {scale, bounds, scene, left, top, labelScale, cardScale} = geometry;
    return `left:${position*app.clientWidth+left}px;top:${top}px;--board-scale:${scale};--label-scale:${labelScale};--card-scale:${cardScale};--panel-width:${bounds.width}px;--panel-height:${bounds.height}px;--scene-height:${scene.height}px;--scene-left:${-bounds.x}px`;
  }
  function frameProperties(geometry: ReturnType<typeof boardGeometry>) {
    const hudScale = geometry.cover ? 1 : geometry.scale;
    return {
      'frame-left':`${geometry.left}px`, 'frame-top':`${geometry.top}px`, 'hud-scale':String(hudScale),
      'frame-width':`${geometry.width}px`,
      'goals-height':`${Math.min(140,Math.max(66,geometry.height*.24))}px`,
    };
  }
  function frameControls(geometry: ReturnType<typeof boardGeometry>) {
    for (const [key,value] of Object.entries(frameProperties(geometry))) app.style.setProperty(`--${key}`,value);
  }
  function worldHTML(scenes: {chapter: number; image?: string; overlays?: string; content: string; label: string; controls?: string}[]) {
    const frames = scenes.map(scene => ({...scene,geometry:imageGeometry(scene.image)}));
    // The page moves the fitted art and its unscaled controls together below all objects.
    const scenery = frames.map(({chapter,image,geometry,controls,overlays},position) => `
      <div class="scene-page" data-chapter="${chapter}" ${chapter === state.chapter ? 'data-active' : ''}
          style="left:${position * app.clientWidth}px;width:${app.clientWidth}px;--page-inset:${geometry.left}px;${Object.entries(frameProperties(geometry)).map(([key,value])=>`--${key}:${value}`).join(';')}">
        <div class="scene-panel" data-chapter="${chapter}" style="${panelStyle(geometry,0)}">${image ? `<img class="scene-art" src="${escape(asset(image))}" alt="">` : ''}${overlays ?? ''}</div>
        ${controls ?? ''}
      </div>`).join('');
    const chapters = frames.map(({chapter,content,label,geometry},position) => `<section class="chapter-panel" data-chapter="${chapter}" style="${panelStyle(geometry,position)}" aria-label="${escape(label)}"><div class="chapter-items-frame"><div class="chapter-items">${content}</div></div></section>`).join('');
    return `<div class="world" data-panel-width="${app.clientWidth}" style="width:${scenes.length*app.clientWidth}px;height:100%"><div class="scene-layer">${scenery}</div><div class="board fixed-locations">${chapters}</div></div>`;
  }
  function chapterHotspotRegion(chapter: number, id: string, element: HTMLElement) {
    const {bounds, scene} = boardGeometry(chapter);
    return hotspotRect(fixedPresentation(chapter, id), activeHotspots(story, chapter).indexOf(id),
      {...layoutSize(element), circular:element.classList.contains('hotspot-circular')}, bounds, scene);
  }
  function chapterObstacles(chapter: number, excludedHotspot?: string) {
    return presentHotspots(story,state,chapter).filter(id=>id!==excludedHotspot).map(id=>{
      const el=panel(chapter)!.querySelector<HTMLElement>(`[data-hotspot="${CSS.escape(id)}"]`)!;
      return chapterHotspotRegion(chapter, id, el);
    });
  }
  function packArrival(checkpointLayout: boolean, source: State | undefined, hotspotBadges: BoardRect[], added?:string[]){
    const tokens=availableTokens(state).filter(t=>t.chapter===state.chapter&&!isFixed(story,t)),fresh=new Set(state.newItems);
    const geometry=boardGeometry(),primitives=indexStory(story).primitives;
    const previousChapter=source?.chapter??state.visited.at(-2);
    const descriptions=tokens.map(t=>{
      const retained=!!added && !added.includes(t.id);
      const position=retained ? undefined : story.items[t.id].icon?.position;
      const start=primitives.has(t.id)&&position&&validCentre(position,geometry.scene.image)?{x:position.x/(geometry.scene.image?.width??geometry.scene.width),y:position.y/(geometry.scene.image?.height??geometry.scene.height)}:undefined;
      const element=tile(t.id)!;
      return {id:t.id,x:t.x,y:t.y,...layoutSize(element),
        headroom:iconNames.headroom(element),
        fresh:fresh.has(t.id),start,fromChapter:source?.tokens[t.id]?.chapter??previousChapter,
        fixed:retained || !!t.hotspot&&!story.chapters[state.chapter].image};
    });
    const hotspots=[...chapterObstacles(state.chapter), ...hotspotBadges];
    const goals=surface.querySelector<HTMLElement>('.scene-page[data-active] :is(.hud-stack,.chapter-next)');
    const goalsTop=goals?(measuredRect(goals).top-measuredRect(panel(state.chapter)!).top)/geometry.scale:geometry.bounds.height;
    const layout=arrivalLayout(descriptions,{bounds:safeBounds(geometry),scene:geometry.scene,goalsTop,previousChapter,hotspots,checkpoint:checkpointLayout});
    state.arrivalDivider=layout.divider!==undefined;
    for(const t of tokens){const p=layout.positions.get(t.id)!;t.x=p.x;t.y=p.y;positionTile(tile(t.id)!,t);}
    const divider=panel(state.chapter)?.querySelector<HTMLElement>('.arrival-divider');
    if(divider){divider.hidden=layout.divider===undefined;if(layout.divider!==undefined)divider.style.top=`${layout.divider}px`;}
    panel(state.chapter)?.classList.toggle('crowded',layout.crowded);
  }
  let tutorialFrame=0;
  function scheduleTutorialUpdate(){cancelAnimationFrame(tutorialFrame);tutorialFrame=requestAnimationFrame(updateTutorial);}
  function renderLanding() {
    const bg = story.cover ?? background(story, 0);
    frameControls(imageGeometry(bg));
    reconcile(surface, `<div class="viewport story-landing">${worldHTML([{chapter: 0, image: bg, content: '', label: `${story.title} opening scene`}])}</div>${readingAction('Start', 'start-story')}`);
    setScroll(0); updateEditingIndicators();
  }
  function beginStory() {
    if (storyStarted) return;
    flushPreview();
    withArtwork(currentArtwork(story, state), () => {
      if (!previewing) recordStoryEntry(catalogueURL.href);
      storyStarted = true; resetGoalView();
      render(true); recordOpening(); save();
    });
  }
  function restartStory() {
    cancelArtworkWait();
    const next = newGame(story);
    withArtwork(currentArtwork(story, next), () => {
      resetGoalView(); closeDialog(); cancelGesture('restart-story'); feedback.clear(); clearCreationLabels();
      const replacing=loadFailed;
      loadFailed=false; storyStarted = true; state = next; chapterSession = captureChapter(state); itemOrder = [];
      encyclopediaHistory = {}; encyclopediaScroll = 0; carouselResume = undefined;
      chapterLesson = undefined;
      render(true); recordOpening();
      if (!dialogContext) showChapterEntry();
      save();
      if (replacing && progressSaveError) {
        closeDialog(); loadFailed=true;
        surface.innerHTML='<div class="load-error"><p>Progress could not be saved.</p><button data-command="retry">Try again</button></div>';
        return;
      }
      if (!previewing) tutorialProgress?.reset();
      if (replacing) prepareStoryDebug();
      authoring?.revealCurrentChapter();
    });
  }
  function fixedPresentation(chapter:number,id:string){
    return hotspotPresentation(story,state,chapter,id);
  }
  function readingIndicator(id: string) {
    return browserReadings(story, state, id).some(reading => reading.encyclopedia.trim())
      ? `<span class="reading-indicator" aria-hidden="true">${openBook}</span>` : '';
  }
  function fixedHTML(chapter: number, id: string, {bounds, scene}: ReturnType<typeof boardGeometry>) {
    const h=fixedPresentation(chapter,id),item=story.items[id],token=state.tokens[id];
    const visual=itemArtwork.visual(item,token.slots,name,asset,undefined,h.icon,true);
    const scenery = visual.size && isSceneArtwork(h, visual.size, scene);
    const fixedVisual = {
      ...visual,
      html: (scenery ? '' : visual.stack) + visual.label + readingIndicator(id),
      className: visual.icon ? visual.className.replace('icon-thing','hotspot-icon').replace('icon-circular','hotspot-circular') : '',
    };
    return {
      overlay: scenery ? `<div class="scene-overlay">${visual.stack}</div>` : '',
      target: hotspotHTML(h, activeHotspots(story, chapter).indexOf(id), fixedVisual, bounds, scene),
    };
  }
  function chapterControls(chapter: number, goals: ReturnType<typeof displayedGoals>) {
    const active = chapter === state.chapter;
    const leaving = active && goalView?.phase === 'leaving';
    const ending = active && state.completed;
    const arrow = active && !ending && goalView?.phase !== 'goals'
      ? `<button class="chapter-next ${leaving ? 'entering' : ''}" data-command="advance" aria-label="Continue story">
          <svg aria-hidden="true" width="30" height="30" viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 15h24m-7-7 7 7-7 7"/>
          </svg>
        </button>` : '';
    if (arrow && !leaving) return arrow;
    const label = active ? 'Read this chapter' : `Read ${story.chapters[chapter].name}`;
    return `<div class="hud-stack location-hud ${leaving ? 'goals-leaving' : ''}" style="--goal-exit-duration:${goalPulseDuration}ms" ${leaving ? 'aria-hidden="true"' : ''}>
      <button class="objective-overlay" ${leaving ? 'disabled' : ''} data-command="story" aria-label="${escape(label)}"><canvas class="objective-backdrop" aria-hidden="true"></canvas><span class="objectives">${goalRows(goals)}${ending ? '<span class="objective-line ending">The End</span>' : ''}</span></button>
    </div>${arrow}`;
  }
  function render(arrival:boolean|string[]=false,finish=true,checkpointLayout=false,arrivalSource?:State){
    if (starting) return;
    const style = getComputedStyle(app);
    const inset = (side: string) => parseFloat(style.getPropertyValue('--safe-' + side)) || 0;
    safeInsets = {top:inset('top'), right:inset('right'), bottom:inset('bottom'), left:inset('left')};
    if (chapterSlide && (chapterSlide.state !== state || chapterSlide.story !== story)) finishChapterSlide(false);
    if (!measuring) scheduleArtwork();
    inputTrace?.record('render:start',{arrival,finish,checkpointLayout});
    if (!storyStarted) { renderLanding(); return; }
    if (chapterSlide) chapterSlide.state = state;
    itemOrder = restoreItemOrder(Object.keys(state.tokens), itemOrder);
    const oldWidth=Number(app.querySelector<HTMLElement>('.world')?.dataset.panelWidth)||app.clientWidth;
    const scroll=expectedScroll*app.clientWidth/oldWidth;
    const goals=displayedGoals(story,state),finished=chapterComplete(story,state),geometry=boardGeometry();
    if (!measuring) goalPulses.observe(story,state);
    const nextView=goalPresentation(goalView,`${story.id}:${state.chapter}`,finished&&!state.completed,reducedMotion.matches);
    const changedView=goalView?.key!==nextView.key||goalView.phase!==nextView.phase;
    if(changedView){cancelGoalTimers();goalView=nextView;}
    const leaving=goalView?.phase==='leaving';
    const gold=new Set<string>();for(const {goal:g,done} of goals)if(done)for(const c of g.conditions)if(matches(state.tokens[c.item.id],c.item)&&(!c.hotspot||state.tokens[c.item.id].hotspot===c.hotspot)){gold.add(c.item.id);if(c.hotspot)gold.add(c.hotspot);}
    frameControls(geometry);
    reconcile(surface,`<div class="viewport">${worldHTML(state.visited.map((chapter,position)=>{
      const geometry=boardGeometry(chapter);
      const controls = chapterControls(chapter, chapter === state.chapter ? goals : goalsForChapter(chapter));
      const fixed = presentHotspots(story,state,chapter).map(id => fixedHTML(chapter, id, geometry));
      return {chapter,controls,image:background(story,chapter),label:`${story.title} scene ${position+1}`,
        overlays: fixed.map(h => h.overlay).join(''),
        content:`${fixed.map(h => h.target).join('')}${availableTokens(state).filter(t=>t.chapter===chapter&&!isFixed(story,t)).map(t=>{
        const item=story.items[t.id],appearance=itemPresentation(story,state.chapter,t.id,state),selected=tile(t.id)?.classList.contains('reading-selected'),visual=itemArtwork.visual(item,t.slots,name,asset,geometry,appearance.icon);
        return `<button class="thing ${visual.className} ${creationLabels.has(t.id)?'newly-created':''} ${selected?'reading-selected pressed':''} ${chapter===state.chapter&&gold.has(t.id)?'goal-met':''}" data-item="${escape(t.id)}" style="left:${t.x}px;top:${t.y}px;z-index:${3+itemOrder.indexOf(t.id)};${visual.style}" aria-label="${escape(name(t.id))}">${visual.stack}${visual.label}${readingIndicator(t.id)}</button>`;
      }).join('')}${chapter===state.chapter&&state.arrivalDivider&&state.newItems.length?`<div class="arrival-divider" style="top:${Math.max(65,Math.min(...state.newItems.map(id=>state.tokens[id]?.y??844))-18)}px"><span>new items</span></div>`:''}`};
    }))}</div>`);
    const viewport=app.querySelector<HTMLElement>('.viewport')!;viewport.onscroll=()=>{if(chapterSlide||boardPress||Number(app.querySelector<HTMLElement>('.world')?.dataset.panelWidth)!==app.clientWidth)return;scheduleTutorialUpdate();if(viewport.scrollLeft!==expectedScroll){expectedScroll=viewport.scrollLeft;save();}}
    // Measure the destination panel with its goals at its settled offset.
    // animateChapterSlide restores the starting offset in the same task, before paint.
    if (arrival) scrollToCurrentChapter();
    else if (chapterSlide) positionChapterMotion(chapterSlide.position);
    else if (boardPress?.axis === 'x') positionChapterMotion(scroll / app.clientWidth);
    else if (drag?.edgePosition !== undefined) positionChapterMotion(drag.edgePosition, true);
    else setScroll(scroll);
    for(const element of surface.querySelectorAll<HTMLElement>('.icon-thing,.hotspot-icon'))iconNames.measure(element);
    const hotspotBadges: BoardRect[] = [];
    const arrivalPanel = arrival ? panel(state.chapter) : undefined;
    for (const element of surface.querySelectorAll<HTMLElement>('.hotspot-icon')) {
      const geometry = elementGeometry(element), {bounds} = geometry;
      const board = safeBounds(geometry);
      const badge = iconNames.position(element, board.width, board.x - bounds.x, board.y);
      if (badge && arrivalPanel?.contains(element)) hotspotBadges.push({...badge, x: bounds.x + badge.x});
    }
    if(arrival){packArrival(checkpointLayout,arrivalSource,hotspotBadges,Array.isArray(arrival) ? arrival : undefined);if(previewing && finish)chapterSession=captureChapter(state,itemOrder);}
    for(const token of availableTokens(state)){const element=tile(token.id);if(element)positionTile(element,token);}
    if (drag?.moved) previewDrag(drag);
    if(changedView&&leaving)animateGoalEntrance();if(finish)showPending();
    if (!measuring) updateEditingIndicators();
    inputTrace?.record('render:finished');
  }
  // Item IDs are name:/id: identities; the separate prefix keeps hotspot feedback unambiguous.
  function feedbackKey(element:HTMLElement){return element.dataset.item??`hotspot:${element.dataset.hotspot}`;}
  function highlight(key:string,pressed:boolean){
    const isHotspot=key.startsWith('hotspot:'),id=isHotspot?key.slice(8):key,selected=isHotspot?undefined:tile(id);
    clearHighlights(selected);
    const locations=[...app.querySelectorAll<HTMLElement>('[data-hotspot]')];
    const identify = (el: HTMLElement) => {
      el.classList.add('pressed');
      el.classList.toggle('reading-selected', pressed);
    };
    if (selected) identify(selected);
    if (isHotspot) locations.filter(el => el.dataset.hotspot === id).forEach(identify);
    if(!pressed||isHotspot)return;
    try{
      const hints=partnerHints(story,state,{kind:'item',id},drag?.id===id&&drag.moved?'from':'either');
      hints.items.forEach(item=>tile(item)?.classList.add('possible'));
      locations.filter(el=>hints.hotspots.has(el.dataset.hotspot!)).forEach(el=>el.classList.add('possible'));
    }catch(error){authoring?.setPreviewStatus(`Partner analysis is unavailable: ${(error as Error).message}`);}
  }
  function clearHighlights(keep?:HTMLElement){app.querySelectorAll<HTMLElement>('.reading-selected').forEach(el=>{if(el!==keep)el.classList.remove('reading-selected');});app.querySelectorAll('.pressed,.possible,.will-create,.will-place').forEach(el=>el.classList.remove('pressed','possible','will-create','will-place'));}
  interface PointerPress {
    pointer:number; el:HTMLElement; startX:number; startY:number; moved:boolean;
  }
  interface Drag extends PointerPress {
    pickup?:Pickup;
    pickupCentre: {x:number; y:number};
    id:string; grabX:number; grabY:number; sizeChapter:number;
    point:Pick<PointerEvent,'clientX'|'clientY'>; lockedChapter?:number; edgeScroll?:DragEdgeScroll;
    edgePosition?:number; edgeSettlement?:{frame:number; to:number};
    resolve?:ReturnType<typeof createDropResolver>;
    tutorialChapter?:number;
  }
  let drag:Drag|undefined;
  let boardPress: {
    id:number; x:number; y:number; started:number; motion:SwipeMotion;
    index:number; left:number; axis?:'x'|'y'; delta:number;
    reading?:ReturnType<typeof readingDrag>; piece?:HTMLElement; iconBounds?:DOMRect; canGoHome:boolean;
  } | undefined;
  function worldOffset(pixels: number) {
    const world = surface.querySelector<HTMLElement>('.world');
    if (world) world.style.transform = pixels ? `translateX(${-pixels}px)` : '';
    goalContrast.schedule();
  }
  function exposedPiece(event: PointerEvent, index: number) {
    if (!wonderOpen() && (dialogContext?.kind !== 'chapter' || pendingEndingOpen())) return;
    // The board stays inert until this becomes a drag. Hit-test visible movable
    // tiles in paint order without enabling any buttons behind the reading.
    const point = {x:event.clientX, y:event.clientY};
    let front: HTMLElement | undefined;
    for (const piece of panel(state.visited[index])?.querySelectorAll<HTMLElement>('.thing[data-item]') ?? []) {
      if (front && Number(piece.style.zIndex) < Number(front.style.zIndex)) continue;
      if (containsPoint(piece.getBoundingClientRect(), point) && getComputedStyle(piece).visibility === 'visible') front = piece;
    }
    return front;
  }
  function trackBoard(event: PointerEvent) {
    const press = boardPress;
    if (!press || press.id !== event.pointerId) return;
    if (press.piece) {
      if (!movedEnough({el:press.piece, startX:press.x, startY:press.y}, event)) return;
      boardPress = undefined;
      readingPress = undefined;
      readingTap = false;
      suppressReleaseClick = true;
      // A borrowed piece goes straight into the drag, without flying home first.
      if (press.iconBounds) discovery.reset();
      if (wonderOpen()) { acknowledgeReading(); closeDialog(); }
      else dismissReading();
      beginItemDrag(press.piece, event, press.x, press.y, press.iconBounds);
      return;
    }
    if (event.type === 'pointermove') press.motion.track(event);
    const scale = previewScale(app);
    const dx = (event.clientX - press.x) / scale, dy = (event.clientY - press.y) / scale;
    if (!press.axis) {
      if (Math.max(Math.abs(dx), Math.abs(dy)) < swipeSlop) return;
      const horizontal = Math.abs(dx) > Math.abs(dy);
      if (press.reading) {
        // A scroll cannot turn into a departure when it reaches the edge.
        if ((horizontal ? dx < 0 || press.index === 0 : dy < 0 || press.reading === 'horizontal') ||
            (event.pointerType === 'touch' && event.timeStamp - press.started > 400)) {
          boardPress = undefined;
          return;
        }
        discovery.settle();
      }
      press.axis = horizontal ? 'x' : 'y';
      if (event.type === 'pointermove') app.setPointerCapture(event.pointerId);
    }
    press.delta = press.axis === 'x' ? dx : dy;
    if (reducedMotion.matches) return;
    if (press.axis === 'y' && press.canGoHome) {
      const offset = Math.max(0, Math.min(app.clientHeight, dy));
      if (options) options.trackHome(offset, false);
      else {
        surface.style.transform = `translateY(${offset}px)`;
        if (press.reading) dialogLayer.style.transform = surface.style.transform;
      }
    }
    if (press.axis !== 'x' || starting || !storyStarted) return;
    if (press.reading) {
      const travel = chapterTravel(press.index, press.index - 1);
      positionChapterMotion(press.index - Math.min(1, Math.max(0, dx / travel)));
      return;
    }
    const width = app.clientWidth;
    const last = state.visited.length - 1;
    const travel = chapterTravel(press.index, press.index - Math.sign(dx));
    const position = press.left / width - dx / travel;
    const tracked = Math.max(0, Math.min(last, press.index + 1, Math.max(press.index - 1, position)));
    positionChapterMotion(tracked);
    const beyond = chapterComplete(story, state) && !state.completed ? Math.min(travel / 4, (position - last) * travel) : 0;
    worldOffset(Math.max(0, beyond));
  }
  // Prevent native overscroll from cancelling a downward pull at the top of the prose.
  dialogLayer.addEventListener('touchmove', event => {
    const press = boardPress;
    if (!press?.reading || event.touches.length !== 1 || !event.cancelable) return;
    const finger = event.touches[0];
    if (press.axis || (press.reading === 'both' && finger.clientY - press.y > Math.abs(finger.clientX - press.x))) event.preventDefault();
  }, {passive:false, signal});
  function cancelReadingDrag() { if (boardPress?.reading) endBoard(undefined, true); }
  dialogLayer.addEventListener('selectstart', cancelReadingDrag, {signal});
  dialogLayer.addEventListener('contextmenu', cancelReadingDrag, {signal});
  function endBoard(event?: PointerEvent, cancelled = false) {
    const press = boardPress;
    if (!press || (event && press.id !== event.pointerId)) return;
    if (event && !cancelled) trackBoard(event);
    if (!boardPress) return; // The release itself can be the first movement of a pickup.
    boardPress = undefined;
    releaseCapture(press.id);
    const down = Math.max(0, press.delta);
    const projected = event && press.axis && !cancelled ? press.motion.project(event, press.axis) : 0;
    if (press.axis === 'y' && press.canGoHome && projected > 0 && completesSwipe(projected)) {
      suppressReleaseClick = true;
      goHome('swipe', down);
      return;
    }
    if (press.axis === 'y' && options && press.canGoHome) options.trackHome(0, !cancelled);
    if (!options && press.axis === 'y') {
      for (const layer of press.reading ? [surface, dialogLayer] : [surface]) {
        if (!layer.style.transform) continue;
        const transform = layer.style.transform;
        layer.style.removeProperty('transform');
        if (!reducedMotion.matches && !cancelled) layer.animate(
          [{transform}, {transform:'translateY(0)'}], {duration:180, easing:'ease-out'});
      }
    }
    worldOffset(0);
    if (press.axis) suppressReleaseClick = true;
    if (press.axis !== 'x' || !storyStarted || starting) return;
    if (cancelled) { resetReadingPosition(); clearChapterMotion(); setScroll(press.left); return; }
    if (press.reading) {
      if (projected > 0 && completesSwipe(projected) && press.index > 0) browseChapter(press.index - 1, press.index);
      else browseChapter(press.index);
      return;
    }
    const direction = -Math.sign(projected);
    const to = press.index + (completesSwipe(projected) ? direction : 0);
    const trackedTravel = chapterTravel(press.index, press.index - Math.sign(press.delta));
    const beyond = reducedMotion.matches ? 0 : Math.min(.25, press.left / app.clientWidth - press.index - press.delta / trackedTravel);
    swipeChapter(to, press.index + beyond);
    if (!chapterSlide) clearChapterMotion();
  }
  let traceTile:HTMLElement|undefined,tracePointer:number|undefined;
  function movedEnough(d:Pick<PointerPress,'el'|'startX'|'startY'>,e:PointerEvent){return Math.hypot(e.clientX-d.startX,e.clientY-d.startY)>5*elementGeometry(d.el).scale*previewScale(app);}
  let hotspotPress:(PointerPress&{key:string})|undefined;
  const feedback=new ItemFeedback(highlight,()=>clearHighlights());
  let hoverPausedAt: {x:number; y:number} | undefined;
  let suppressReleaseClick=false;
  const historyTap = new HistoryTap();
  function onEmptyBoard(target: Element) {
    return !dialogContext && !target.closest('[data-item], [data-hotspot], button, a[href], .hud-stack, input, textarea, select, [contenteditable]');
  }
  function boardReady() {
    return committed && entranceSettled && storyStarted && !starting && !leaving && !loadFailed && !pendingArtwork &&
      !chapterSlide && !dialogContext && !mobileDebug.isOpen && !drag && !hotspotPress;
  }
  // See every contact before controls, capture or the primary-pointer filter can consume it.
  document.addEventListener('pointerdown', event => {
    suppressReleaseClick = false;
    if (event.pointerType === 'mouse') hoverPausedAt = undefined;
    if (event.pointerType !== 'touch') return historyTap.cancel();
    const target = event.target;
    historyTap.down(event, boardReady() && !previewing && target instanceof Element &&
      surface.contains(target) && onEmptyBoard(target), previewScale(app));
  }, {capture:true, signal});
  function sizeCarriedItem(d: Drag, chapter: number) {
    if (d.sizeChapter === chapter) return;
    d.sizeChapter = chapter;
    const geometry = boardGeometry(chapter);
    const icon = itemPresentation(story, state.chapter, d.id, state).icon;
    if (icon && d.el.classList.contains('icon-thing')) {
      const {width, height} = itemArtwork.displaySize(icon, asset, geometry);
      d.el.style.setProperty('--icon-width', width + 'px');
      d.el.style.setProperty('--icon-height', height + 'px');
    }
    d.el.style.setProperty('--card-scale', String(geometry.cardScale));
    d.el.style.setProperty('--label-scale', String(geometry.labelScale));
  }
  function dragDestination(d:Drag,e:Pick<PointerEvent,'clientX'|'clientY'>) {
    const world=app.querySelector('.world')!.getBoundingClientRect();
    let index=Math.max(0,Math.min(state.visited.length-1,Math.floor((e.clientX-world.left)/(app.clientWidth*previewScale(app)))));
    if (d.edgePosition !== undefined && surface.querySelector('.chapter-carry')) {
      const from = Math.floor(d.edgePosition);
      // Both boards meet here in the view. Target the side the cursor is on.
      const seam = panel(state.visited[from])!.getBoundingClientRect().right;
      index = e.clientX >= seam ? Math.ceil(d.edgePosition) : from;
    }
    const chapter=d.lockedChapter??state.visited[index],scene=panel(chapter)!,rect=scene.getBoundingClientRect();
    const {scale,bounds}=boardGeometry(chapter);
    const size=scale*previewScale(app);
    // The held drawing follows the pickup point even beyond the page edge.
    // Targeting uses this same geometry; fitting happens only after the drop.
    sizeCarriedItem(d,chapter);
    const {width,height}=layoutSize(d.el);
    const pointer={x:(e.clientX-rect.left)/size+bounds.x,y:(e.clientY-rect.top)/size};
    const position={x:pointer.x-d.grabX*width,y:pointer.y-d.grabY*height};
    return {chapter,scene,position,pointer,rectangle:{x:rect.left+(position.x-bounds.x)*size,y:rect.top+position.y*size,width:width*size,height:height*size}};
  }
  function dropTargets(scene:HTMLElement,chapter:number):DropTarget<HTMLElement>[] {
      return [...scene.querySelectorAll<HTMLElement>('[data-item],[data-hotspot]')].map(el=>{
        const rect=el.getBoundingClientRect();
        // Stations share the authored circle/rectangle geometry used by lint/layout.
        const region=el.dataset.hotspot
          ? hotspotRect(fixedPresentation(chapter,el.dataset.hotspot),0,{width:rect.width,height:rect.height,circular:el.classList.contains('hotspot-circular')})
          : {x:rect.x,y:rect.y,width:rect.width,height:rect.height};
        if(el.dataset.hotspot){region.x=rect.x+(rect.width-region.width)/2;region.y=rect.y+(rect.height-region.height)/2;}
        return {value:el,item:el.dataset.item,hotspot:el.dataset.hotspot,chapter,region,zIndex:Number(getComputedStyle(el).zIndex)||0};
      });
  }
  function dropAt(d:Drag,e:Pick<PointerEvent,'clientX'|'clientY'>,destination:ReturnType<typeof dragDestination>):DropResolution<HTMLElement> {
    try {
      d.resolve??=createDropResolver(story,state,d.id);
      const clip = surface.querySelector('.chapter-carry') ? destination.scene.querySelector('.chapter-items-frame')?.getBoundingClientRect() : undefined;
      return d.resolve({x:e.clientX,y:e.clientY},destination.rectangle,dropTargets(destination.scene,destination.chapter),clip);
    } catch(error) {
      inputTrace?.record('drop:error',{message:(error as Error).message,stack:(error as Error).stack});
      authoring?.setPreviewStatus(`Partner analysis is unavailable: ${(error as Error).message}`);
      return {ambiguous:[]};
    }
  }
  document.addEventListener('keydown', event => {
    if (!boardReady() || boardPress || historyTap.active ||
       (event.target !== document.body && !app.contains(event.target as Node))) return;
    const direction = !previewing && historyShortcut(event);
    if (direction) {
      event.preventDefault();
      navigateHistory(direction);
      return;
    }
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    browseChapter(Math.round(expectedScroll / app.clientWidth) + (event.key === 'ArrowLeft' ? -1 : 1));
  }, {signal});
  app.addEventListener('pointerdown',e=>{
    if (leaving || chapterSlide || !committed || (!entranceSettled && !starting)) return;
    landGoals?.();
    tutorialOverlay.modality(e.pointerType);
    const el=(e.target as Element).closest<HTMLElement>('[data-item],[data-hotspot]');
    const emptyBoard = onEmptyBoard(e.target as Element);
    if (boardPress && boardPress.id !== e.pointerId) {
      // Keep the primary swipe live until the touches actually qualify as a tap.
      if (emptyBoard && e.pointerType === 'touch') return;
      endBoard(undefined, true);
      if (!el) return;
    }
    const popup = !loadFailed && isReadingSurface(e.target);
    if ((emptyBoard || popup) && !boardPress && !drag && !hotspotPress && !pendingArtwork && e.isPrimary && e.button === 0) {
      const reading = popup ? readingDrag(e, dialogLayer) : undefined;
      if (popup && !reading) return;
      const index = Math.round(expectedScroll / app.clientWidth);
      const icon = discovery.pickupAt(e);
      const piece = e.target === dialogBackdrop ? exposedPiece(e, index) : icon?.tile;
      boardPress = {id:e.pointerId, x:e.clientX, y:e.clientY, motion:new SwipeMotion(e, previewScale(app)), index,
        left:expectedScroll, delta:0, reading, started:e.timeStamp, piece, iconBounds:icon?.bounds, canGoHome:popup || !!entryContext?.fromCarousel};
      return;
    }
    if(!el||drag||hotspotPress||document.querySelector('dialog')||e.button!==0){
      inputTrace?.record('press:ignored',{reason:!el?'no-item':drag||hotspotPress?'gesture-active':e.button!==0?'other-button':'dialog-open'});return;
    }
    if(inputTrace?.enabled){traceTile=el;tracePointer=e.pointerId;}
    // Pointer feedback owns this press; a compatibility click must not leave touch focus hovering.
    e.preventDefault();
    if(el.dataset.hotspot){hotspotPress={key:feedbackKey(el),pointer:e.pointerId,el,startX:e.clientX,startY:e.clientY,moved:false};feedback.begin(hotspotPress.key);app.setPointerCapture(e.pointerId);inputTrace?.record('hotspot:begin');updateTutorial();return;}
    beginItemDrag(el,e);
  });
  function beginItemDrag(el:HTMLElement, e:PointerEvent, startX=e.clientX, startY=e.clientY, iconBounds?:DOMRect) {
    const id=el.dataset.item!;feedback.begin(id);
    const pickup = previewing ? undefined : run?.raise(id,currentView());
    itemOrder = pickup ? run!.order : [...itemOrder.filter(item => item !== id), id];
    app.querySelectorAll<HTMLElement>('[data-item]').forEach(item => { item.style.zIndex = String(3 + itemOrder.indexOf(item.dataset.item!)); });
    save();
    const bounds=iconBounds ?? el.getBoundingClientRect(),boardScale=elementGeometry(el).scale*previewScale(app);
    // Pickup location, not encounter history or the panel crossed mid-drag, owns the restriction.
    const pickupCentre = {x:bounds.x + bounds.width / 2, y:bounds.y + bounds.height / 2};
    const chapter = state.tokens[id].chapter;
    drag={id,pickup,pickupCentre,pointer:e.pointerId,el,startX,startY,grabX:(startX-bounds.left)/bounds.width,grabY:(startY-bounds.top)/bounds.height,sizeChapter:chapter,moved:false,point:{clientX:e.clientX,clientY:e.clientY},lockedChapter:chapter===state.chapter?chapter:undefined};
    if(drag.lockedChapter===undefined){
      const gesture=drag;
      const viewport = app.querySelector<HTMLElement>('.viewport')!;
      gesture.edgeScroll = new DragEdgeScroll(viewport, () => {
        const {left, width} = measuredRect(viewport);
        const artworkWidth = chapterFrameWidth(gesture.edgePosition ?? viewport.scrollLeft / viewport.clientWidth);
        const inset = (width - artworkWidth) / 2;
        return {left:left + inset, right:left + width - inset};
      }, distance => scrollHeldItem(gesture, viewport, distance), direction => settleHeldItem(gesture, direction));
    }
    // The stable app owns capture even if an artwork load or redraw updates the tile.
    if (e.type !== 'pointerup') app.setPointerCapture(e.pointerId);
    inputTrace?.record('drag:begin',{rectangle:{x:bounds.x,y:bounds.y,width:bounds.width,height:bounds.height},boardScale});
    goalPulses.pickup();
    updateTutorial();
  }
  document.addEventListener('pointermove',e=>{
    if (hoverPausedAt && e.pointerType === 'mouse' && Math.hypot(e.clientX - hoverPausedAt.x, e.clientY - hoverPausedAt.y) >= 2) {
      hoverPausedAt = undefined;
      // The mouse may still be inside the exposed piece, with no new pointerover.
      if (e.target instanceof Element && app.contains(e.target)) hoverTarget(e);
    }
    historyTap.track(e);
    trackBoard(e);
    if(hotspotPress?.pointer===e.pointerId){hotspotPress.moved ||= movedEnough(hotspotPress,e);return;}
    if(!drag||e.pointerId!==drag.pointer)return;
    if(!drag.moved&&movedEnough(drag,e)){drag.moved=true;inputTrace?.record('drag:recognized');highlight(drag.id,true);}if(!drag.moved)return;
    drag.point={clientX:e.clientX,clientY:e.clientY};
    drag.edgeScroll?.update(e.clientX / previewScale(app));
    previewDrag(drag);
  }, {signal});
  function scrollHeldItem(d: Drag, viewport: HTMLElement, distance: number) {
    const position = d.edgePosition ?? viewport.scrollLeft / viewport.clientWidth;
    const next = distance > 0 ? Math.floor(position) + 1 : Math.ceil(position) - 1;
    const interval = chapterTravel(next, next - Math.sign(distance));
    const target = position + distance / interval;
    d.edgePosition = distance > 0 ? Math.min(next, target) : Math.max(next, target);
    positionChapterMotion(d.edgePosition, true);
    previewDrag(d);
  }
  function settleHeldItem(d: Drag, direction: number) {
    const from = d.edgePosition;
    if (from === undefined) return;
    const origin = direction > 0 ? Math.floor(from) : Math.ceil(from);
    const next = origin + direction;
    const distance = (from - origin) * chapterTravel(origin, next);
    const to = completesSwipe(distance) ? next : origin;
    const finish = () => {
      d.edgeSettlement = undefined;
      d.edgePosition = undefined;
      clearChapterMotion();
      setScroll(to * app.clientWidth);
      previewDrag(d);
      save();
    };
    if (from === to || reducedMotion.matches || document.hidden) { finish(); return; }

    const started = performance.now();
    const settlement = d.edgeSettlement = {frame:0, to};
    const tick = (now: number) => {
      const progress = Math.min(1, (now - started) / 180);
      if (progress === 1 || reducedMotion.matches || document.hidden) { finish(); return; }
      const eased = 1 - (1 - progress) ** 3;
      d.edgePosition = from + (to - from) * eased;
      positionChapterMotion(d.edgePosition, true);
      previewDrag(d);
      settlement.frame = requestAnimationFrame(tick);
    };
    settlement.frame = requestAnimationFrame(tick);
  }
  function finishCarryMotion(d: Drag, destination?: number) {
    const settlement = d.edgeSettlement;
    if (settlement) cancelAnimationFrame(settlement.frame);
    if (d.edgePosition === undefined) return;
    if (settlement || surface.querySelector('.chapter-carry')) {
      clearChapterMotion();
      const index = destination === undefined ? settlement?.to ?? Math.round(d.edgePosition) : state.visited.indexOf(destination);
      setScroll(index * app.clientWidth);
    }
    save();
  }
  function previewDrag(d:Drag){
    const destination=dragDestination(d,d.point),source=d.el.closest<HTMLElement>('[data-chapter]')!.getBoundingClientRect(),size=elementGeometry(d.el).scale;
    if (tutorialProgress?.combinations === 1 && d.tutorialChapter !== destination.chapter) scheduleTutorialUpdate();
    const displayedScale = size * previewScale(app);
    d.el.style.scale=String(boardGeometry(destination.chapter).scale/size);
    d.el.style.transformOrigin='top left';
    d.el.classList.add('dragging');app.classList.add('is-dragging');
    d.el.style.left=`${(destination.rectangle.x-source.left)/displayedScale}px`;d.el.style.top=`${(destination.rectangle.y-source.top)/displayedScale}px`;
    for (const motion of d.el.getAnimations()) if (motion.id === 'drop-slip') motion.cancel();
    iconNames.follow(d.el);
    app.querySelectorAll('.will-create,.will-place').forEach(e=>e.classList.remove('will-create','will-place'));
    const {target, action, usefulPlacement, ambiguous}=dropAt(d,d.point,destination);
    inputTrace?.record('drag:preview',{chapter:destination.chapter,position:destination.position,rectangle:destination.rectangle,target:target?feedbackKey(target):null,action,usefulPlacement,ambiguous});
    if(target&&!ambiguous.length&&(action||usefulPlacement))target.classList.add(action?'will-create':'will-place');
    if (action?.b) tile(action.b)?.classList.add('will-create');
    ambiguous.forEach(id => tile(id)?.classList.add('possible'));
  }
  function releaseCapture(pointer:number){if(app.hasPointerCapture(pointer))app.releasePointerCapture(pointer);}
  function restoreGestureTile(d:NonNullable<typeof drag>){
    d.el.style.removeProperty('scale');d.el.style.removeProperty('transform-origin');
    d.el.classList.remove('dragging');app.classList.remove('is-dragging');
    const token=state.tokens[d.id];
    if(token&&d.el.isConnected){
      sizeCarriedItem(d,token.chapter);
      d.el.style.removeProperty('--card-scale');d.el.style.removeProperty('--label-scale');
      positionTile(d.el,token);
    }
    inputTrace?.record('drag:restored',{item:d.id});
    // A cancelled or ambiguous drop has no commit to reveal the next wonder.
    if (!pendingArtwork && state.pending[0]?.kind === 'wonder' && !dialogContext) showPending();
  }
  function endDrag(e:PointerEvent,cancel=false){
    inputTrace?.record('gesture:end-request',{pointer:e.pointerId,cancel});
    if(hotspotPress?.pointer===e.pointerId){
      const press=hotspotPress;hotspotPress=undefined;releaseCapture(e.pointerId);
      // Fixed targets keep the press, but attempted drags cannot become taps.
      if(cancel)feedback.clear();
      else if(feedback.release(press.key,!press.moved&&!movedEnough(press,e))){suppressReleaseClick=true;read(press.key.slice(8));}
      return;
    }
    if(!drag||drag.pointer!==e.pointerId){inputTrace?.record('drag:end-ignored',{reason:drag?'different-pointer':'no-active-drag'});return;}const d=drag;drag=undefined;
    d.edgeScroll?.stop();releaseCapture(d.pointer);
    if(cancel){inputTrace?.record('drag:cancel',{reason:'pointercancel',item:d.id});finishCarryMotion(d);restoreGestureTile(d);feedback.clear();return;}
    // A quick release can be the first event reporting travel beyond click tolerance.
    if(!d.moved&&!movedEnough(d,e)){inputTrace?.record('drag:click',{item:d.id,travel:Math.hypot(e.clientX-d.startX,e.clientY-d.startY),threshold:5*elementGeometry(d.el).scale*previewScale(app)});restoreGestureTile(d);if(feedback.release(d.id,true)){suppressReleaseClick=true;read(d.id);}return;}
    // Resolve the final rectangle from release coordinates before resetting any drag visuals.
    const destination=dragDestination(d,e),{target,action,ambiguous,usefulPlacement,retainsPlacement}=dropAt(d,e,destination);
    inputTrace?.record('drop:resolved',{item:d.id,pointer:{x:e.clientX,y:e.clientY},chapter:destination.chapter,position:destination.position,rectangle:destination.rectangle,target:target?feedbackKey(target):null,action,ambiguous});
    d.el.style.removeProperty('scale');d.el.style.removeProperty('transform-origin');
    d.el.classList.remove('dragging');app.classList.remove('is-dragging');
    finishCarryMotion(d,destination.chapter);
    if(action)commit(action,{pickup:d.pickup});
    else if(!ambiguous.length){
      const geometry = boardGeometry(destination.chapter), bounds = safeBounds(geometry);
      const size = layoutSize(d.el);
      const release = fitOnBoard(destination.position.x, destination.position.y, size.width, size.height, bounds);
      const hotspot = target?.dataset.hotspot;
      const accepted = hotspot && (usefulPlacement || retainsPlacement || authoredPoint('place', d.id, hotspot, destination.chapter));
      const rejectStation = hotspot && !accepted && hotspotDefinition(story, destination.chapter, hotspot).rebuffBadDrops;
      let slip;
      if (rejectStation && target) {
        const station = chapterHotspotRegion(destination.chapter, hotspot, target);
        const held = destination.rectangle, scale = geometry.scale * previewScale(app);
        const back = {x:(d.pickupCentre.x - held.x - held.width / 2) / scale,
          y:(d.pickupCentre.y - held.y - held.height / 2) / scale};
        slip = rejectHotspot({...destination.position, ...size}, station, bounds, back,
          chapterItemRects(destination.chapter, d.id), geometry.bounds);
      } else if (!accepted) {
        const neighbours = [...destination.scene.querySelectorAll<HTMLElement>('[data-item]')]
          .filter(el => el.dataset.item !== d.id)
          .map(el => ({rect:{...tileRect(el), ...layoutSize(el)}, mask:() => slipArtwork.mask(el)}));
        slip = slipDrop({rect:{...release, ...size}, mask:() => slipArtwork.mask(d.el)}, neighbours,
          bounds, {x:d.startX - e.clientX, y:d.startY - e.clientY}, destination.pointer);
      }
      commit({type:'move', item:d.id, chapter:destination.chapter, ...(slip ?? release), ...(accepted ? {hotspot} : {})});
      // Releasing capture can expose a neutral hotspot even without a slide.
      // Wait for fresh mouse input before treating that as a hover.
      if (e.pointerType === 'mouse' && (slip || (hotspot && !accepted))) {
        hoverPausedAt = {x:e.clientX, y:e.clientY};
      }
      if (slip) {
        const from = rejectStation ? destination.position : release;
        if (!reducedMotion.matches) tile(d.id)?.animate([{translate:`${from.x - slip.x}px ${from.y - slip.y}px`}, {translate:'0 0'}],
          {id:'drop-slip', duration:rejectStation ? 180 : 110, easing:rejectStation ? 'ease-out' : 'cubic-bezier(.12,.66,.32,1)'});
      }
    }
    restoreGestureTile(d);
    if(inputTrace?.enabled)requestAnimationFrame(()=>{
      if(!inputTrace?.enabled)return;
      const element=tile(d.id),rect=element?.getBoundingClientRect(),style=element&&getComputedStyle(element);
      inputTrace.record('drop:after-frame',{item:d.id,rectangle:rect?{x:rect.x,y:rect.y,width:rect.width,height:rect.height}:null,transform:style?.transform,scale:style?.scale});
    });
    if(!document.querySelector('dialog')&&state.tokens[d.id]?.status==='available')feedback.release(d.id,false);else feedback.clear();
  }
  document.addEventListener('pointerup', e => {
    const direction = historyTap.up(e);
    endBoard(e); endDrag(e);
    if (direction && boardReady() && !boardPress) navigateHistory(direction);
    else updateTutorial();
  }, {signal});
  document.addEventListener('pointercancel',e=>{historyTap.cancel();endBoard(e,true);endDrag(e,true);updateTutorial();}, {signal});
  function cancelGesture(reason:string){
    historyTap.cancel();
    inputTrace?.record('gesture:cancel',{reason});endBoard(undefined,true);if(hotspotPress){const pointer=hotspotPress.pointer;hotspotPress=undefined;releaseCapture(pointer);feedback.clear();}if(drag){const d=drag;drag=undefined;d.edgeScroll?.stop();releaseCapture(d.pointer);finishCarryMotion(d);restoreGestureTile(d);feedback.clear();}updateTutorial();
  }
  window.addEventListener('blur',()=>{cancelGesture('window-blur');feedback.clear();}, {signal});
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) historyTap.cancel();
    if (document.hidden) cancelReadingDrag();
    updateTutorial();
  }, {signal});
  app.addEventListener('lostpointercapture',e=>{
    const {pointerId,buttons}=e as PointerEvent;
    // Chrome can end capture on a buttons=0 move before delivering pointerup.
    // Keep that gesture for the document's release handler, using its final coordinates.
    // Losing capture while a button is still held remains an interrupted gesture.
    if(e.target===app && buttons!==0 &&
      (drag?.pointer===pointerId||hotspotPress?.pointer===pointerId||boardPress?.id===pointerId))cancelGesture('lost-pointer-capture');
  });
  function hoverTarget(e: PointerEvent) {
    if (e.pointerType !== 'mouse' || hoverPausedAt || drag || hotspotPress) return;
    const el = (e.target as Element).closest<HTMLElement>('[data-item],[data-hotspot]');
    if (el && !document.querySelector('dialog')) feedback.hover(feedbackKey(el));
  }
  app.addEventListener('pointerover', hoverTarget);
  app.addEventListener('pointerout', e => {
    if (e.pointerType !== 'mouse' || hoverPausedAt || drag || hotspotPress) return;
    const next = e.relatedTarget instanceof Element ? e.relatedTarget.closest<HTMLElement>('[data-item],[data-hotspot]') : null;
    feedback.hover(next && app.contains(next) ? feedbackKey(next) : undefined);
  });
  // Also reject queued/synthetic activation, rather than relying only on inert.
  app.addEventListener('click', e => {
    if (suppressReleaseClick && e.detail > 0) {
      suppressReleaseClick = false; e.preventDefault(); e.stopImmediatePropagation();
    }
    // A quick second press where the arrow was must not become a Begin click
    // if the new dialog happens to place its button under the same point.
    if ((chapterSlide || !entranceSettled && !starting) && (!dialogLayer.contains(e.target as Node) || e.detail > 1)) {
      e.preventDefault(); e.stopImmediatePropagation();
    }
  }, true);
  app.addEventListener('keydown', e => {
    if (((chapterSlide || !entranceSettled && !starting) && !dialogLayer.contains(e.target as Node)) || (e.repeat && (e.key === 'Enter' || e.key === ' '))) e.preventDefault();
  }, true);
  app.addEventListener('click',e=>{
    const element=e.target as Element;
    const item=element.closest<HTMLElement>('[data-item]');if(item&&e.detail===0){read(item.dataset.item!);return;}
    const home = element.closest<HTMLAnchorElement>('a.popup-home');
    if (home) {
      if (!plainNavigation(e, home)) return;
      e.preventDefault();
      goHome('home');
      return;
    }
    const target=element.closest<HTMLElement>('[data-command]');if(!target)return;
    const command=target.dataset.command;
    if(target instanceof HTMLAnchorElement)e.preventDefault();
    if(command==='retry'){void start();return;}
    if(command==='debug'){toggleDebugPanel();return;}
    flushPreview();
    if(command==='start-story')beginStory();
    else if(command==='dismiss')commit({type:'dismiss'});
    else if(command==='wonder-entry')commit({type:'dismiss'}, {openWonderEntry:true});
    else if(command==='advance')commit({type:'advance'});
    else if(command==='close')dismissReading();
    else if(command==='restart-options') {
      if (!closeRestartOptions()) {
        target.setAttribute('aria-expanded', 'true');
        dialogLayer.querySelector<HTMLButtonElement>('.restart-options button')?.focus({preventScroll:true});
      }
    }
    else if(command==='confirm-reset-story')confirmRestart();
    else if(command==='cancel-restart')cancelRestart();
    else if(command==='reset-story' && dialogContext?.kind==='confirm' && dialogContext.restart==='story')restartStory();
    else if(command==='reset-chapter' && dialogContext?.kind==='chapter'){
      const {chapter} = dialogContext;
      closeRestartOptions(true);
      if (chapter !== state.chapter || hasLaterRedo()) confirmRestart('chapter');
      else restartVisit(chapter);
    }
    else if(command==='restart-from-chapter' && dialogContext?.kind==='confirm' && dialogContext.restart==='chapter'){
      const {chapter} = dialogContext;
      if (canReadChapter(chapter) && (chapter !== state.chapter || hasLaterRedo())) restartVisit(chapter);
      else cancelRestart();
    }
    else if(command==='story'){
      const chapter = Number(target.closest<HTMLElement>('.scene-page')?.dataset.chapter);
      if (!canReadChapter(chapter)) return;
      if (!previewing) tutorialProgress?.openedGoals();
      goalPulses.resetCounter();
      showChapterReading(chapter);
      moveGoals('reading');
      save();
    }
    else if(command==='encyclopedia') { acknowledgeEnding(); openEncyclopedia(); }
    else if(command==='encyclopedia-read') {
      const item = target.dataset.reading!;
      openEncyclopedia(item, true);
    }
    else if(command==='encyclopedia-back')backToEncyclopediaIndex();
  });
  window.addEventListener('resize',()=>{cancelGesture('window-resize');if(state && !starting && !loadFailed && !dialogContext)render();}, {signal});
  window.addEventListener('storage', event => {
    if (tutorialProgress?.refresh(event)) updateTutorial();
  }, {signal});
  window.addEventListener('pageshow', event => {
    if (event.persisted && leaving) {
      leaving = false;
      dialogLayer.inert = false;
      if (dialogLayer.querySelector('dialog.wonder')) { discovery.reset(); closeDialog(); }
      if (dialogContext?.kind === 'confirm') cancelRestart();
      carouselResume = undefined;
      showPending();
      save();
    }
  }, {signal});
  const gameResize = new ResizeObserver(entries => {
    inputTrace?.record('layout:resize-observer',{sizes:entries.map(entry=>({width:entry.contentRect.width,height:entry.contentRect.height}))});
    landGoals?.();
    cancelGesture('game-resize');
    if (state && !starting && !loadFailed) render(false,false);
  });
  gameResize.observe(app);
  function escapeDialog() {
    if (closeRestartOptions(true)) return;
    if (dialogContext?.kind === 'confirm') { cancelRestart(); return; }
    if (dialogContext?.kind === 'pending') commit({ type: 'dismiss' });
    else if (dialogContext?.kind === 'encyclopedia' && dialogContext.detail && !bookIsSpread()) backToEncyclopediaIndex();
    else dismissReading();
  }
  dialogLayer.addEventListener('keydown', event => { if (event.key === 'Escape') { event.preventDefault(); if (!event.repeat) escapeDialog(); } });
  function isReadingSurface(target: EventTarget | null) {
    const kind = dialogContext?.kind;
    if (kind !== 'entry' && kind !== 'chapter' && kind !== 'pending' && kind !== 'confirm') return false;
    return target instanceof Element && (target === dialogBackdrop || !!target.closest('dialog.intertitle, dialog.wonder')) &&
      !target.closest('button, a, .restart-control');
  }
  function hitsWonderArrow(event: MouseEvent) {
    if (event.target !== dialogBackdrop || !wonderOpen()) return false;
    const arrow = surface.querySelector('.scene-page[data-active] .chapter-next');
    if (!arrow || !containsPoint(arrow.getBoundingClientRect(), {x:event.clientX, y:event.clientY})) return false;
    // Include the board in this synchronous hit test only. The browser accounts
    // for the moving arrow's rounded edge and any pieces painted above it.
    const inert = surface.inert;
    surface.inert = false;
    try {
      return document.elementsFromPoint(event.clientX, event.clientY).find(el => surface.contains(el)) === arrow;
    } finally { surface.inert = inert; }
  }
  let readingPress: {id: number; x: number; y: number; time: number} | undefined;
  let readingTap = false;
  let mouseDismiss: number | undefined;
  dialogLayer.addEventListener('pointerdown', event => {
    clearTimeout(mouseDismiss);
    readingTap = false;
    // Tapping selected prose clears the selection. A separate backdrop tap still closes.
    readingPress = event.isPrimary && event.button === 0 && isReadingSurface(event.target) &&
      (event.target === dialogBackdrop || getSelection()?.isCollapsed)
      ? {id:event.pointerId, x:event.clientX, y:event.clientY, time:event.timeStamp} : undefined;
  });
  dialogLayer.addEventListener('pointermove', event => {
    if (readingPress?.id === event.pointerId && Math.hypot(event.clientX - readingPress.x, event.clientY - readingPress.y) > 8) readingPress = undefined;
  });
  dialogLayer.addEventListener('pointerup', event => {
    if (readingPress?.id !== event.pointerId) return;
    readingTap = isReadingSurface(event.target) && event.timeStamp - readingPress.time < 500 &&
      Math.hypot(event.clientX - readingPress.x, event.clientY - readingPress.y) <= 8;
    readingPress = undefined;
  });
  dialogLayer.addEventListener('pointercancel', () => { readingPress = undefined; readingTap = false; });
  // Wait for the click so the same tap cannot activate the board underneath.
  dialogLayer.addEventListener('click', event => {
    const tap = readingTap;
    readingTap = false;
    if (!tap || !event.detail || !isReadingSurface(event.target)) return;
    const context = dialogContext;
    const dismiss = () => {
      if (context !== dialogContext || signal.aborted || (event.target !== dialogBackdrop && !getSelection()?.isCollapsed)) return;
      flushPreview();
      if (hitsWonderArrow(event)) {
        while (state.pending[0]?.kind === 'wonder') dismissNotice();
        discovery.reset();
        closeDialog();
        commit({type:'advance'});
        return;
      }
      escapeDialog();
    };
    // Give a second mouse click on prose time to select a word.
    if (event instanceof PointerEvent && event.pointerType === 'mouse' && event.target instanceof Element && event.target.closest('.reading-text')) {
      mouseDismiss = window.setTimeout(dismiss, 280);
    } else dismiss();
  });
  if(import.meta.env.DEV){
    inputTrace=new DragTrace(app,()=>{
      const element=drag?.el??traceTile,id=element?.dataset.item,token=id?state?.tokens[id]:undefined;
      return {
        chapter:state?.chapter,actions:state?.actions.length,dialog:dialogContext?.kind??null,
        focused:document.hasFocus(),visibility:document.visibilityState,
        drag:drag?{id:drag.id,pointer:drag.pointer,moved:drag.moved,startX:drag.startX,startY:drag.startY,grabX:drag.grabX,grabY:drag.grabY}:null,
        hotspotPress:hotspotPress?{key:hotspotPress.key,pointer:hotspotPress.pointer,moved:hotspotPress.moved,startX:hotspotPress.startX,startY:hotspotPress.startY}:null,captured:tracePointer!==undefined&&app.hasPointerCapture(tracePointer),
        item:token?{id:token.id,x:token.x,y:token.y,chapter:token.chapter,status:token.status,hotspot:token.hotspot??null}:null,
        tile:element?{connected:element.isConnected,left:element.style.left,top:element.style.top,dragging:element.classList.contains('dragging')}:null,
      };
    });
    import.meta.hot?.on('vite:beforeFullReload',()=>inputTrace?.record('vite:before-full-reload'));
  }
  const ready = start();
  return {
    ready, commitEntry, finishEntry,
    focusEntry() {
      app.querySelector<HTMLElement>('dialog button, .load-error button')?.focus({preventScroll:true});
    },
    setEntryOverlay(inert: boolean) { dialogLayer.inert = inert; },
    dispose() {
      lifecycle.abort(); gameResize.disconnect(); landGoals?.();
      finishChapterSlide(false);
      cancelGesture('leave-story'); cancelArtworkWait(); closeDialog();
      clearTimeout(previewTimer); clearCreationLabels(); resetGoalView();
      cancelAnimationFrame(artworkFrame); cancelAnimationFrame(tutorialFrame);
      tutorialOverlay.show(); mobileDebug.close();
      if (options && authoring) {
        if (authoring.store.unsaved) options.drafts.set(documentURL, authoring.store);
        else options.drafts.delete(documentURL);
      }
      diagnostics?.dispose(); authoring?.dispose(); inputTrace?.dispose();
      workspace.remove();
    },
  };
}
