## The chapter belongs to the playthrough, not to the current shared UI script.
default story_chapter_num = None

init python:
    def infer_story_chapter(filename, return_stack=(), fallback=1):
        import re
        basename = str(filename).replace("\\", "/").rsplit("/", 1)[-1]
        if basename.startswith("prologue"):
            return 0
        match = re.match(r"chapter([1-5])(?:_|\.)", basename)
        if match:
            return int(match.group(1))
        if basename == "script.rpy":
            return 1
        # Closest caller first; helpers may call more shared helper scripts.
        for label in reversed(return_stack):
            match = re.search(r"(?:^|_)(?:chapter|ch)([1-5])(?:_|$)", str(label))
            if match:
                return int(match.group(1))
            if "prologue" in str(label):
                return 0
        return fallback if type(fallback) is int and 0 <= fallback <= 5 else 1

    def current_story_chapter():
        chapter = store.story_chapter_num
        if type(chapter) is int and 0 <= chapter <= 5:
            return chapter
        # Legacy saves do not have the new explicit field. This is read-only:
        # never freeze a guess made while drawing a shared screen into the save.
        filename = renpy.get_filename_line()[0]
        return infer_story_chapter(filename, renpy.get_return_stack(),
            getattr(store, "combat_injury_chapter", 1))
