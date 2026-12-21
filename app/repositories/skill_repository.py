import json
from pathlib import Path


class SkillRepository:

    def __init__(self):
        self._base_dir = Path(__file__).resolve().parent.parent
        self._skills_file = self._base_dir / "data" / "skills.json"
        self._synonyms_file = self._base_dir / "data" / "synonyms.json"
        self._skills = self._load_json(self._skills_file)
        self._synonyms = self._load_json(self._synonyms_file)

    def _load_json(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_skill(self, skill_name):
        return self._skills.get(skill_name)

    def get_synonym(self, word):
        return self._synonyms.get(word, word)
