import pandas as pd
from io import BytesIO

def process_excel(uploaded_file):
    xls = pd.ExcelFile(uploaded_file)

    df_in = pd.read_excel(xls, sheet_name='来货数量')
    df_po = pd.read_excel(xls, sheet_name='PO数量')

    in_sku_col = 'sku'
    in_qty_col = '来货数量'
    po_sku_col = 'SKU编码'
    po_qty_col = '数量'

    df_po.insert(0, '序号', range(1, len(df_po) + 1))
    df_po['来货数量'] = 0

    arrival_dict = {}

    for _, row in df_in.iterrows():
        sku = str(row[in_sku_col]).strip()
        qty = row[in_qty_col]
        if pd.isna(qty):
            qty = 0
        arrival_dict[sku] = arrival_dict.get(sku, 0) + qty

    remain_list = []

    for sku, total_arrival_qty in arrival_dict.items():
        remain_qty = total_arrival_qty

        mask = df_po[po_sku_col].astype(str).str.strip() == sku
        po_rows = df_po[mask].sort_values('序号')

        for idx, po_row in po_rows.iterrows():
            if remain_qty <= 0:
                break

            po_qty = po_row[po_qty_col]
            allocate_qty = min(remain_qty, po_qty)

            df_po.at[idx, '来货数量'] = allocate_qty
            remain_qty -= allocate_qty

        if remain_qty > 0:
            remain_list.append({
                'sku': sku,
                '剩余数量': remain_qty
            })

    output = BytesIO()

    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df_in.to_excel(writer, sheet_name='来货数量', index=False)
        df_po.to_excel(writer, sheet_name='PO数量', index=False)

        if remain_list:
            df_remain = pd.DataFrame(remain_list)
        else:
            df_remain = pd.DataFrame(columns=['sku', '剩余数量'])

        df_remain.to_excel(writer, sheet_name='补PR-SKU清单', index=False)

    output.seek(0)
    return output
