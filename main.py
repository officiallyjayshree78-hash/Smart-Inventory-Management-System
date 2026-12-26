import sqlite3
import streamlit as st
from inventory import Inventory
from validation import CONFIG
from calculations import inventory_value, potential_profit, profit_margin, stock_status, total_inventory_value
from reports import report_csv

st.set_page_config(page_title='Stock Intelligence', page_icon='📦', layout='wide')
st.title('Stock Intelligence')
st.caption('Inventory & business management | Core Python · SQLite · Streamlit')

try:
    inventory = Inventory()
    products = inventory.get_products()
except (sqlite3.Error, OSError) as exc:
    st.error(f'Database error: {exc}')
    st.stop()

page = st.sidebar.radio('Workspace', ['Dashboard', 'Register Product', 'Stock Management', 'Business Reports', 'About Project'])
st.sidebar.success('Database connected')
st.sidebar.caption('Educational prototype | v1.0')

if page == 'Dashboard':
    a, b, c, d = st.columns(4)
    a.metric('Products', len(products))
    b.metric('Stock units', sum(p[3] for p in products))
    c.metric('Inventory value', f'₹{total_inventory_value(products):,}')
    d.metric('Stock alerts', sum(p[3] <= p[6] for p in products))
    search = st.text_input('Search product').strip().lower()
    records = [{'ID':p[0], 'Product':p[1], 'Category':p[2], 'Stock':p[3], 'Value (INR)':inventory_value(p[3], p[4]), 'Status':stock_status(p[3], p[6])} for p in products if search in (p[0]+' '+p[1]).lower()]
    if records:
        st.dataframe(records, hide_index=True)
    else:
        st.info('No matching products. Register a product to begin.')

elif page == 'Register Product':
    with st.form('register'):
        pid = st.text_input('Product ID', placeholder='PRD001')
        name = st.text_input('Product name')
        category = st.selectbox('Category', CONFIG['categories'])
        a, b = st.columns(2)
        stock = a.number_input('Opening stock', min_value=0, step=1)
        minimum = b.number_input('Minimum stock', min_value=0, value=CONFIG['minimum_stock'], step=1)
        cost = a.number_input('Purchase price (INR)', min_value=0, step=1)
        price = b.number_input('Selling price (INR)', min_value=0, step=1)
        submit = st.form_submit_button('Register product')
    if submit:
        try:
            inventory.add_product((pid.strip().upper(), name.strip(), category, stock, cost, price, minimum))
            st.success('Product registered successfully')
        except sqlite3.IntegrityError:
            st.error('Duplicate product ID or invalid data')
        except (ValueError, sqlite3.Error) as exc:
            st.error(str(exc))
        except OSError as exc:
            st.warning(f'Check the dashboard before retrying: {exc}')

elif page == 'Stock Management':
    if not products:
        st.info('Register a product first.')
    else:
        names = {p[0]:p for p in products}
        pid = st.selectbox('Product', list(names), format_func=lambda key: f'{key} - {names[key][1]}')
        st.metric('Available stock', names[pid][3])
        operation = st.radio('Operation', ['Stock IN', 'Stock OUT'])
        qty = st.number_input('Quantity', min_value=1, step=1)
        if st.button('Update stock'):
            try:
                inventory.update_stock(pid, qty if operation == 'Stock IN' else -qty)
                st.session_state['stock_notice'] = 'Stock updated successfully'
                st.rerun()
            except (ValueError, sqlite3.Error) as exc:
                st.error(str(exc))
            except OSError as exc:
                st.warning(f'Check stock before retrying: {exc}')
        if 'stock_notice' in st.session_state:
            st.success(st.session_state.pop('stock_notice'))

elif page == 'Business Reports':
    st.metric('Potential gross profit', f'₹{sum(potential_profit(p[3], p[4], p[5]) for p in products):,}')
    st.caption('Estimate assuming all stock sells at the listed price; excludes expenses and taxes.')
    if products:
        st.dataframe([{'Product':p[1], 'Stock':p[3], 'Cost':p[4], 'Price':p[5], 'Potential profit':potential_profit(p[3], p[4], p[5]), 'Margin (%)':profit_margin(p[4], p[5])} for p in products], hide_index=True)
        st.download_button('Download CSV report', report_csv(products).encode('utf-8-sig'), 'inventory_report.csv', 'text/csv')
    else:
        st.info('No products available.')

else:
    st.subheader('About Stock Intelligence')
    st.write('An educational industry-oriented inventory application. It combines OOP, validation, SQLite transactions, JSON configuration, CSV reports, file handling and automated tests.')
    st.write('Prices use whole rupees. Designed for local demonstration, not production deployment.')
