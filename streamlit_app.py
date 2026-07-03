# Import python packages
import streamlit as st
import os
from snowflake.snowpark.functions import col, when_matched

# Write directly to the app
st.title(f":cup_with_straw: Pending Smoothie Orders :cup_with_straw:")
st.write(
  """Orders that need to be filled.
  """
)

#name_on_order = st.text_input('Name on Smoothie')
#st.write('The name on your Smoothie will be:', name_on_order)

cnx = st.connection("snowflake")
session = cnx.session()
my_dataframe = session.table("smoothies.public.orders") \
    .filter(col('ORDER_FILLED') == 0) \
    .collect()

if my_dataframe:
    editable_df = st.data_editor(my_dataframe)
    #st.dataframe(data=my_dataframe, use_container_width=True)

    submitted = st.button('Submit')

    if submitted:
        #session.sql(my_insert_stmt).collect()
        #st.success('Someone clicked the button.', icon="👍")
        og_dataset = session.table("smoothies.public.orders")
        edited_dataset = session.create_dataframe(editable_df)
        try:
            og_dataset.merge(edited_dataset
                     , (og_dataset['ORDER_UID'] == edited_dataset['ORDER_UID'])
                     , [when_matched().update({'ORDER_FILLED': edited_dataset['ORDER_FILLED']})]
                    )
            st.success('Order(s) updated!.', icon="👍")
        except:
            st.write('Something went wrong.')
else:
    st.success('There are no pending orders right now', icon="👍")
