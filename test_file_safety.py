"""Filesystem regression checks; no model download or user files."""
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

class SafetyTests(unittest.TestCase):
    def test_copy_repeat_collision_and_output_boundary(self):
        stubs = {}
        for name, cls in [('text_extractor', 'TextExtractor'), ('embedding_generator', 'EmbeddingGenerator'), ('clusterer', 'DocumentClusterer')]:
            module = types.ModuleType(name)
            setattr(module, cls, type(cls, (), {}))
            stubs[name] = module
        with patch.dict(sys.modules, stubs):
            spec = importlib.util.spec_from_file_location('organizer_safety_test', Path(__file__).with_name('file_organizer.py'))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        organizer = module.GenreBasedFileOrganizer()
        organizer.text_extractor.is_supported = lambda path: path.endswith('.docx')
        organizer.extract_texts = lambda paths, callback: ['stub'] * len(paths)
        organizer.generate_embeddings = lambda texts, callback: texts
        organizer.cluster_files = lambda embeddings, count, callback: [0] * len(embeddings)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory)
            (source/'a').mkdir(); (source/'b').mkdir()
            (source/'a'/'same.docx').write_text('first')
            (source/'b'/'same.docx').write_text('second')
            organizer.organize_files(source)
            self.assertEqual(len(organizer.file_paths), 2)
            organizer.organize_files(source)
            self.assertEqual(len(organizer.file_paths), 2)
            files = list((source/'Sorted'/'Cluster_0').glob('*.docx'))
            self.assertEqual(len(files), 4)
            self.assertEqual({p.read_text() for p in files}, {'first','second'})
            with self.assertRaises(ValueError): organizer.organize_files(source, source)
            with self.assertRaises(ValueError): organizer.organize_files(source, source.parent)
            organizer.organize_files(source, source/'Moved', copy_files=False)
            self.assertFalse((source/'a'/'same.docx').exists())

if __name__ == '__main__': unittest.main()
