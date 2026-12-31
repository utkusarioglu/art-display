import { useTree } from "@headless-tree/react";
import { selectionFeature, syncDataLoaderFeature } from "@headless-tree/core";
import useSwr from "swr";
import { useSqlQueryInput } from "../../../../hooks/sql/sql-query-input.mts";
import cn from "classnames";
import { TreeRow } from "../../../elems/tree-row/TreeRow";
import s from "./sql-name-tree.module.css";

interface TreeNode {
  id: string;
  name: string;
  type: "directory" | "sql";
  children: string[];

  // Application-specific metadata
  path: string;
  size?: number;
  modifiedAt?: string;
}

export const SqlNameTree = () => {
  const { setName, refresh, disabled } = useSqlQueryInput();
  const { data, isLoading, error } = useSwr("/api/sql/query-paths");

  if (isLoading) return <span> loading tree</span>;
  if (error) return <span>{error.stack || error.toString()}</span>;

  const tree = useTree<TreeNode>({
    rootItemId: "root",

    getItemName: (item) => item.getItemData().name,

    isItemFolder: (item) => item.getItemData().type === "directory",

    dataLoader: {
      getItem: (id) => data[id],
      getChildren: (id) => data[id].children,
    },

    features: [syncDataLoaderFeature, selectionFeature],
  });

  return (
    <div {...tree.getContainerProps()} className={cn(s.container)}>
      <ol>
        {tree.getItems().map((item) => (
          <li>
            <TreeRow
              {...item.getProps()}
              color="transparent"
              disabled={disabled}
              level={item.getItemMeta().level}
              expanded={item.isExpanded()}
              key={item.getId()}
              rowType={item.getItemData().type}
              refresh={refresh}
              onClick={(e) => {
                item.getProps().onClick(e);
                const data = item.getItemData();
                if (data.type === "sql") {
                  console.log(data);
                  setName(data.id);
                }
              }}
            >
              <div
                className={cn("treeitem", {
                  // focused: item.isFocused(),
                  expanded: item.isExpanded(),
                  selected: item.isSelected(),
                  folder: item.isFolder(),
                })}
              >
                {item.getItemName()}
              </div>
            </TreeRow>
          </li>
        ))}
      </ol>
    </div>
  );
};
