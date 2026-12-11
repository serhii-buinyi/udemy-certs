"""Build Udemy practice-test JSON + CSV from the chapter markdown files.

Pipeline
  1. parse   chapterN_*questions_answers.md -> question records
  2. inline  shared scenario prose into every member question (Udemy imports each
             question standalone, so a shared block above a group is lost)
  3. split   matching questions into one multiple-choice question per numbered item
  4. emit    udemy_json/chapterN.json and udemy_json/chapterN_udemy_import.csv

Ordering questions ("place these in order") have no faithful multiple-choice form
and are excluded; they are listed in the run report.
"""
import re, os, csv, json, glob, sys

P = '/Users/serhiibuinyi/Projects/CISSP'
OUT = os.path.join(P, 'udemy_json')

# Per-question stem templates for the matching questions. {item} is the numbered item.
# Ch1's two use the exact wording already imported to Udemy — do not change them.
MATCH_TEMPLATE = {
    (1, 2):    'Which description best matches the wireless attack term “{item}”?',
    (1, 88):   'Which description best matches the laws and industry standard “{item}”?',
    (2, 36):   'Which data category most specifically applies to the data element “{item}”?',
    (3, 36):   'Which description best matches the architecture security concept “{item}”?',
    (3, 110):  'Which description best matches the security model “{item}”?',
    (4, 7):    'Which protocol is commonly associated with TCP port {item}?',
    (5, 75):   'Which security control category best describes the control “{item}”?',
    (5, 81):   'Which authentication factor category best matches the technique “{item}”?',
    (6, 9):    'Which description best matches the nmap port status message “{item}”?',
    (6, 55):   'Which description best matches the port scanning technique “{item}”?',
    (7, 19):   'Which description best matches the term “{item}”?',
    (7, 53):   'Which description best matches the disaster recovery site type “{item}”?',
    (8, 65):   'Which description best matches the code testing method “{item}”?',
    (8, 94):   'Which description best matches the term “{item}”?',
    (9, 36):   'Which level of knowledge best matches the testing methodology “{item}”?',
    (9, 48):   'Which type of authentication factor is “{item}”?',
    (10, 90):  'Which description best matches the IP address {item}?',
    (10, 109): 'Which description best matches the purpose of the tool “{item}”?',
    (11, 43):  'What is the maximum cable length for {item}?',
    (11, 64):  'Which description best matches the report type “{item}”?',
    (12, 11):  'Which description best matches the protocol “{item}”?',
    (12, 118): 'Which network port is commonly used by the service “{item}”?',
}
# Ch9 Q48 is inverted: the book matches lettered factors to numbered types, so the
# generated question asks about a lettered factor and offers the numbered types.
INVERTED = {(9, 48)}


def chapter_files():
    fs = glob.glob(os.path.join(P, 'chapter*_questions_answers.md'))
    return sorted(fs, key=lambda p: int(re.search(r'chapter(\d+)', p).group(1)))


def parse_chapter(path):
    ch = int(re.search(r'chapter(\d+)', path).group(1))
    t = open(path, encoding='utf-8').read()
    domain = re.match(r'#\s*Chapter \d+:\s*(.+?)\s*—', t.split('\n')[0]).group(1).strip()

    # scenario blocks: marker -> prose, and the question range it covers
    scenarios = {}
    for m in re.finditer(r'(?m)^\*\*Scenario[^:]*[:(].*$', t):
        line = m.group(0)
        rng = re.search(r'Q?(\d+)\s*[-–]\s*Q?(\d+)', line[:70])
        if not rng:
            continue
        prose = re.sub(r'^\*\*Scenario[^:]*:\*\*\s*', '', line).strip()
        for n in range(int(rng.group(1)), int(rng.group(2)) + 1):
            scenarios[n] = prose

    hdrs = [(m.start(), m.end(), int(m.group(1)), 'SKIP' in m.group(0).upper())
            for m in re.finditer(r'(?m)^## Q(\d+).*$', t)]
    out = []
    for i, (hs, he, n, skip) in enumerate(hdrs):
        if skip:
            continue
        blk = t[he:(hdrs[i + 1][0] if i + 1 < len(hdrs) else len(t))]
        qpart = blk.split('**Correct Answer', 1)[0]
        stem = re.search(r'\*\*Question:\*\*\s*(.*?)(?=\n[A-G]\.\s|\n\d+\.\s|\Z)',
                         qpart, re.S).group(1).strip()
        opts = {}
        for om in re.finditer(r'(?m)^([A-G])\.\s+(.+)$', qpart):
            opts.setdefault(om.group(1), om.group(2).strip())
        items = [(int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d+)\.\s+(.+)$', qpart)]
        answer = re.search(r'\*\*Correct Answer:\*\*\s*(.+)', blk).group(1).strip()
        expl = re.search(r'\*\*Explanation:\*\*\s*(.+?)(?=\n\s*---|\Z)', blk, re.S).group(1).strip()
        expl = re.sub(r'\s+', ' ', expl)

        # scenario inlining: prepend the shared prose, drop the "(X scenario)" tag
        if n in scenarios:
            stem = re.sub(r'^\(([^)]*scenario[^)]*)\)\s*', '', stem, flags=re.I)
            stem = scenarios[n] + '\n\n' + stem
        stem = re.sub(r'^\(([^)]*scenario[^)]*)\)\s*', '', stem, flags=re.I)
        stem = re.sub(r'[ \t]+', ' ', stem).strip()

        out.append(dict(ch=ch, n=n, stem=stem, opts=opts, items=items,
                        answer=answer, expl=expl, domain=domain))
    return out


def classify(answer):
    if re.fullmatch(r'[A-G]', answer):
        return 'single'
    if re.fullmatch(r'([A-G0-9]+=[A-G0-9]+)(,\s*[A-G0-9]+=[A-G0-9]+)*', answer):
        return 'matching'
    if re.fullmatch(r'[A-G](,\s*[A-G])+', answer):
        return 'ordering'
    return 'unknown'


def to_records(q, report):
    ch, n = q['ch'], q['n']
    kind = classify(q['answer'])
    base = f"chapter{ch}-Q{n}"
    if kind == 'single':
        letters = sorted(q['opts'])
        return [dict(id=base, question=q['stem'],
                     answers=[q['opts'][k] for k in letters],
                     correct_response=str(letters.index(q['answer']) + 1),
                     correct_letters=q['answer'], overall_explanation=q['expl'],
                     domain=q['domain'])]
    if kind == 'ordering':
        report['ordering'].append(f'ch{ch} Q{n}')
        return []
    if kind != 'matching':
        report['unknown'].append(f'ch{ch} Q{n}')
        return []

    tpl = MATCH_TEMPLATE.get((ch, n))
    if not tpl:
        report['no_template'].append(f'ch{ch} Q{n}')
        return []
    key = dict(p.split('=') for p in re.split(r',\s*', q['answer']))
    recs = []
    if (ch, n) in INVERTED:
        # lettered items -> numbered options
        opt_nums = [str(i) for i, _ in q['items']]
        answers = [txt for _, txt in q['items']]
        for idx, (letter, item_txt) in enumerate(sorted(q['opts'].items()), 1):
            num = key.get(letter)
            if num is None or num not in opt_nums:
                report['bad_key'].append(f'ch{ch} Q{n} {letter}')
                continue
            recs.append(dict(id=f'{base}-{idx}', question=tpl.format(item=item_txt),
                             answers=answers,
                             correct_response=str(opt_nums.index(num) + 1),
                             correct_letters=num, overall_explanation=q['expl'],
                             domain=q['domain']))
        return recs
    letters = sorted(q['opts'])
    answers = [q['opts'][k] for k in letters]
    for idx, (num, item_txt) in enumerate(q['items'], 1):
        letter = key.get(str(num))
        if letter is None or letter not in q['opts']:
            report['bad_key'].append(f'ch{ch} Q{n} item {num}')
            continue
        recs.append(dict(id=f'{base}-{idx}', question=tpl.format(item=item_txt),
                         answers=answers,
                         correct_response=str(letters.index(letter) + 1),
                         correct_letters=letter, overall_explanation=q['expl'],
                         domain=q['domain']))
    return recs


HEADER = ['Question', 'Question Type',
          'Answer Option 1', 'Explanation 1', 'Answer Option 2', 'Explanation 2',
          'Answer Option 3', 'Explanation 3', 'Answer Option 4', 'Explanation 4',
          'Answer Option 5', 'Explanation 5', 'Answer Option 6', 'Explanation 6',
          'Correct Answers', 'Overall Explanation', 'Domain']


def write_csv(path, recs):
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        for r in recs:
            row = [r['question'], 'multiple-choice']
            for i in range(6):
                row.append(r['answers'][i] if i < len(r['answers']) else '')
                row.append('')
            row += [r['correct_response'], r['overall_explanation'], r['domain']]
            w.writerow(row)


def main():
    os.makedirs(OUT, exist_ok=True)
    report = dict(ordering=[], unknown=[], no_template=[], bad_key=[])
    grand = []
    print(f"{'Ch':>3} {'md Q':>5} {'rows':>5} {'split+':>6} {'ordering-':>9}  domain")
    for f in chapter_files():
        qs = parse_chapter(f)
        ch = qs[0]['ch']
        before = len(report['ordering'])
        recs = []
        for q in qs:
            recs.extend(to_records(q, report))
        dropped = len(report['ordering']) - before
        split_gain = len(recs) - (len(qs) - dropped)
        json.dump(recs, open(f'{OUT}/chapter{ch}.json', 'w', encoding='utf-8'),
                  indent=1, ensure_ascii=False)
        write_csv(f'{OUT}/chapter{ch}_udemy_import.csv', recs)
        grand.extend(recs)
        print(f"{ch:>3} {len(qs):>5} {len(recs):>5} {split_gain:>6} {dropped:>9}  {qs[0]['domain']}")
    json.dump(grand, open(f'{OUT}/all_questions.json', 'w', encoding='utf-8'),
              indent=1, ensure_ascii=False)
    print(f"\nTOTAL rows: {len(grand)}")
    for k, v in report.items():
        if v:
            print(f'  {k}: {len(v)} -> {v}')


if __name__ == '__main__':
    main()
