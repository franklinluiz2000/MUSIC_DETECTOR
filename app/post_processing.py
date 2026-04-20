def group_results(results, gap_tolerance=5):
    grouped = []
    results = sorted(results, key=lambda x: (x['trilha'], x['inicio']))

    current = None

    for r in results:
        if current is None:
            current = r.copy()
            continue

        if r['trilha'] == current['trilha'] and r['inicio'] <= current['fim'] + gap_tolerance:
            current['fim'] = r['fim']
            current['similaridade'] = max(current['similaridade'], r['similaridade'])
        else:
            grouped.append(current)
            current = r.copy()

    if current:
        grouped.append(current)

    return grouped