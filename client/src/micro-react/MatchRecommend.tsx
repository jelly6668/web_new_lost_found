export interface MatchItem {
  id: number;
  title: string;
  description?: string;
  location?: string;
  type?: 'lost' | 'found';
  category_name?: string;
}

export interface MatchRecommendProps {
  matches?: readonly MatchItem[];
}

export default function MatchRecommend({
  matches = [],
}: MatchRecommendProps): JSX.Element {
  return (
    <section className="match-recommend" aria-label="疑似匹配">
      <h2>疑似匹配物品</h2>
      {matches.length === 0 ? (
        <p className="empty">暂无疑似匹配</p>
      ) : (
        <ul>
          {matches.map((item) => (
            <li key={item.id}>
              <strong>{item.title}</strong>
              {item.category_name && <span> · {item.category_name}</span>}
              {item.location && <span> · {item.location}</span>}
              {item.description && <p>{item.description}</p>}
            </li>
          ))}
        </ul>
      )}
      <style>{`
        .match-recommend { margin-top: 20px; padding: 20px; background: #fff; border-radius: 8px; }
        .match-recommend ul { list-style: none; padding: 0; margin: 0; }
        .match-recommend li { padding: 12px 0; border-bottom: 1px solid #e5e7eb; }
        .match-recommend li:last-child { border-bottom: 0; }
        .match-recommend p { margin: 6px 0 0; color: #606266; }
        .empty { color: #909399; }
      `}</style>
    </section>
  );
}
