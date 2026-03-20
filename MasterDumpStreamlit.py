import streamlit as st
import pandas as pd


# File uploader function
def file_uploader():
    # loading multiple files
    uploaded_file_facebook = st.file_uploader("Choose a Facebook file", type="xlsx")
    uploaded_file_live_chat = st.file_uploader("Choose a Live Chat file", type="xlsx")
    uploaded_file_playstore = st.file_uploader("Choose a Play Store file", type="xlsx")
    uploaded_file_XPP = st.file_uploader("Choose an XPP file", type="xlsx")
    uploaded_file_twitter = st.file_uploader("Choose a Twitter file", type="xlsx")
    uploaded_file_instagram = st.file_uploader("Choose an Instagram file", type="xlsx")
    uploaded_file_likedin = st.file_uploader("Choose a LinkedIn file", type="xlsx")
    file_processing(uploaded_file_facebook, uploaded_file_live_chat, uploaded_file_playstore, 
                    uploaded_file_XPP, uploaded_file_twitter, uploaded_file_instagram, uploaded_file_likedin)
# File processing function
def file_processing(uploaded_file_facebook, uploaded_file_live_chat, uploaded_file_playstore,
                    uploaded_file_XPP, uploaded_file_twitter, uploaded_file_instagram, uploaded_file_likedin):
    
    # Creating empty dataframes for each platform
    facebook_data_new = pd.DataFrame()
    live_chat_data_new = pd.DataFrame()
    playstore_data_new = pd.DataFrame()
    xpp_data_new = pd.DataFrame()
    twitter_data_new = pd.DataFrame()
    instagram_data_fet_new = pd.DataFrame()
    linkedin_data_FET_new = pd.DataFrame()
    
    
    # Process Facebook file
    # Checking the condition if the file is uploaded or not
    if uploaded_file_facebook is not None:
        facebook = pd.ExcelFile(uploaded_file_facebook)
        facebook_data = facebook.parse(facebook.sheet_names[0])
        facebook_data.columns = facebook_data.columns.str.strip()
        # Adding the Facebook suffix to all the columns in facebook_data
        facebook_data.columns = [col + ' Facebook ' for col in facebook_data.columns.str.strip()]
        facebook_data_new = facebook_data[['Case Reference Id Facebook ','Case Status Facebook ','Final Lob Facebook ','Customer Name Facebook ','Customer Id Facebook ','Case Type Facebook ','Type Facebook ','Sub Type Facebook ','Sub Sub Type Facebook ','Final Sentiment Facebook ','Circle Facebook ','customer VOC Facebook ']]
        # Renaming the columns of facebook_data
        facebook_data_new.rename(columns={'Case Reference Id Facebook ': 'Case Reference Id',
                               'Case Status Facebook ': 'Case Status',
                                'Final Lob Facebook ': 'Lob',
                                'Customer Name Facebook ': 'Customer Name',
                                'Customer Id Facebook ': 'Customer Id',
                                'Case Type Facebook ': 'Case Type',
                                'Type Facebook ': 'Type',
                                'Sub Type Facebook ': 'Sub Type',
                                'Sub Sub Type Facebook ': 'Sub Sub Type',
                                'Final Sentiment Facebook ': 'Sentiment',
                                'Circle Facebook ': 'Circle',
                                'customer VOC Facebook ': 'customer VOC'}, inplace=True)
        facebook_data_new['Process'] = 'Facebook'
        facebook_data_new = facebook_data_new[(facebook_data_new['Case Reference Id'].isnull()) == False]
        #facebook_data_new.head()
        st.write("Facebook Data:")
        st.dataframe(facebook_data_new)
        
    # Process Live Chat file
    # Checking the condition if the file is uploaded or not
    if uploaded_file_live_chat is not None:
        live_chat = pd.ExcelFile(uploaded_file_live_chat)
        live_chat_data = live_chat.parse(live_chat.sheet_names[0])
        live_chat_data.columns = live_chat_data.columns.str.strip()
        live_chat_data.columns = [col + ' Live Chat ' for col in live_chat_data.columns.str.strip()]

        live_chat_data_new = live_chat_data[['Case Reference Id Live Chat ',
                                     'Case Status Live Chat ',
                                     'LOB Live Chat ',
                                     'Customer Name Live Chat ',
                                     'Customer Phone Live Chat ',
                                     'Type Live Chat ',
                                     'Livechat Type Live Chat ',
                                     'Livechat Sub Type Live Chat ',
                                     'Livechat Sub Sub Type Live Chat ',
                                     'Circle Live Chat ']]
        # Renaming the columns of live_chat_data
        live_chat_data_new.rename(columns={'Case Reference Id Live Chat ': 'Case Reference Id',
                               'Case Status Live Chat ': 'Case Status', 
                                'LOB Live Chat ': 'Lob',
                                'Customer Name Live Chat ': 'Customer Name',
                                'Customer Phone Live Chat ': 'Customer Id',
                                'Type Live Chat ': 'Type',
                                'Livechat Type Live Chat ': 'Sub Type',
                                'Livechat Sub Type Live Chat ': 'Sub Sub Type',
                                'Livechat Sub Sub Type Live Chat ': 'Sentiment',
                                'Circle Live Chat ': 'Circle'}, inplace=True)
        live_chat_data_new['Process'] = 'Live Chat'
        live_chat_data_new = live_chat_data_new[(live_chat_data_new['Case Reference Id'].isnull()) == False]
        st.write("Live Chat Data:")
        st.dataframe(live_chat_data_new)
        
    # Process Play Store file
    # Checking the condition if the file is uploaded or not 
    if uploaded_file_playstore is not None:
        playstore = pd.ExcelFile(uploaded_file_playstore)
        playstore_data = playstore.parse(playstore.sheet_names[0])
        playstore_data.columns = playstore_data.columns.str.strip()
        playstore_data.columns = [col + ' Play Store ' for col in playstore_data.columns.str.strip()]
        playstore_data_new = playstore_data[['Case Reference Id Play Store '
                                     ,'Case Status Play Store ',
                                     'LOB Play Store ',
                                     'Customer Name Play Store ',
                                     'Customer Id Play Store ',
                                     'Case Type Play Store ',
                                     'Type Play Store ',
                                     'Playstore Sub Type Play Store ',
                                     'Playstore Sub Sub Type Play Store ',
                                     'Sentiment Play Store ',
                                     'Circle Play Store ',
                                     'customer VOC Play Store ']]
        # reanming the columns of playstore_data_new
        playstore_data_new.rename(columns={'Case Reference Id Play Store ': 'Case Reference Id',
                               'Case Status Play Store ': 'Case Status', 
                                'LOB Play Store ': 'Lob',
                                'Customer Name Play Store ': 'Customer Name',
                                'Customer Id Play Store ': 'Customer Id',
                                'Case Type Play Store ': 'Case Type',
                                'Type Play Store ': 'Type',
                                'Playstore Sub Type Play Store ': 'Sub Type',
                                'Playstore Sub Sub Type Play Store ': 'Sub Sub Type',
                                'Sentiment Play Store ': 'Sentiment',
                                'Circle Play Store ': 'Circle',
                                'customer VOC Play Store ': 'customer VOC'}, inplace=True)
        playstore_data_new['Process'] = 'Play Store'
        playstore_data_new = playstore_data_new[(playstore_data_new['Case Reference Id'].isnull()) == False]
        st.write("Play Store Data:")
        st.dataframe(playstore_data_new)
    
    # Process XPP file
    # Checking the condition if the file is uploaded or not
    if uploaded_file_XPP is not None:
        xpp = pd.ExcelFile(uploaded_file_XPP)
        xpp_data = xpp.parse(xpp.sheet_names[0])   
        xpp_data.columns = xpp_data.columns.str.strip()
        xpp_data.columns = [col + ' XPP ' for col in xpp_data.columns.str.strip()]
        xpp_data_new = xpp_data[['Ticket ID XPP ','Status XPP ','Full name XPP ','Type XPP ']]
        # renaming the columns of xpp_data_new
        xpp_data_new.rename(columns={'Ticket ID XPP ': 'Case Reference Id',
                                 'Status XPP ': 'Case Status', 
                                  'Full name XPP ': 'Customer Name',
                                  'Type XPP ': 'Type'}, inplace=True)
        xpp_data_new['Process'] = 'XPP'
        xpp_data_new = xpp_data_new[(xpp_data_new['Case Reference Id'].isnull()) == False]
        st.write("XPP Data:")
        st.dataframe(xpp_data_new)
        
    # Process Twitter file
    # Checking the condition if the file is uploaded or not
    if uploaded_file_twitter is not None:
        twitter = pd.ExcelFile(uploaded_file_twitter)
        twitter_data = twitter.parse(twitter.sheet_names[0])
        twitter_data.columns = twitter_data.columns.str.strip()
        twitter_data.columns = [col + ' Twitter ' for col in twitter_data.columns.str.strip()]
        twitter_data_new = twitter_data[['Case Reference Id Twitter ',
                                 'Case Status Twitter ',
                                 'Lob Twitter ',
                                 'Final Lob Twitter ',
                                 'Customer Name Twitter ',
                                 'Customer Id Twitter ',
                                 'Verified Profile Twitter ',
                                 'Case Type Twitter ',
                                 'Case URL Twitter ',
                                 'Type Twitter ',
                                 'Sub Type Twitter ',
                                 'Sub Sub Type Twitter ',
                                 'Final Sentiment Twitter ',
                                 'Circle Twitter ',
                                 'customer VOC Twitter ']]
        #renaming the columns of twitter_data_new
        twitter_data_new.rename(columns={'Case Reference Id Twitter ': 'Case Reference Id',
                                 'Case Status Twitter ': 'Case Status',
                                 'Lob Twitter ': 'Lob',
                                 'Final Lob Twitter ': 'Final Lob',
                                 'Customer Name Twitter ': 'Customer Name',
                                 'Customer Id Twitter ': 'Customer Id',
                                 'Verified Profile Twitter ': 'Verified Profile',
                                 'Case Type Twitter ': 'Case Type',
                                 'Case URL Twitter ': 'Case URL',
                                 'Sub Type Twitter ': 'Sub Type',
                                'Sub Sub Type Twitter ': 'Sub Sub Type',
                                'Final Sentiment Twitter ': 'Sentiment',
                                'Circle Twitter ': 'Circle',
                                'customer VOC Twitter ': 'customer VOC',
                                 'Type Twitter ': 'Type'}, inplace=True)
        twitter_data_new['Process'] = 'Twitter'
        twitter_data_new = twitter_data_new[(twitter_data_new['Case Reference Id'].isnull()) == False]
        st.write("Twitter Data:")
        st.dataframe(twitter_data_new)

    # Process Instagram file
    # Checking the condition if the file is uploaded or not 
    if uploaded_file_instagram is not None:
        instagram = pd.ExcelFile(uploaded_file_instagram)
        instagram_data_fet = instagram.parse(instagram.sheet_names[1])
        instagram_data_fet.columns = instagram_data_fet.columns.str.strip()
        instagram_data_fet.columns = [col + ' Instagram ' for col in instagram_data_fet.columns.str.strip()]
        instagram_data_fet_new = instagram_data_fet[['Post/ DM- Link Instagram ', # Link or Case Reference Id
                                             'Initial Status Instagram ',
                                             'LOB Instagram ',
                                             'Username Instagram ',
                                             'Name Instagram ',
                                             'Profile Instagram ',
                                             'RTN Instagram ',
                                             'Type Instagram ',
                                             'Sub type Instagram ',
                                             'Sub sub type Instagram ',
                                             'Circle Instagram ',
                                             'Network Type Instagram ',
                                             'VOC Instagram ']]
        # renaming the columns of instagram_data_fet_new
        instagram_data_fet_new.rename(columns={'Post/ DM- Link Instagram ': 'Link',
                                 'Initial Status Instagram ': 'Case Status',
                                  'LOB Instagram ': 'Lob',
                                  'Username Instagram ': 'Customer Name',
                                  'Name Instagram ': 'Customer Id',
                                  'Type Instagram ': 'Type',
                                   'Profile Instagram ': 'Profile',
                                  'RTN Instagram ': 'Customer Phone',
                                  'Sub type Instagram ': 'Sub Type',
                                  'Sub sub type Instagram ': 'Sub Sub Type',
                                  'Circle Instagram ': 'Circle',
                                  'Network Type Instagram ': 'Network Type',
                                  'VOC Instagram ': 'customer VOC'}, inplace=True)
        instagram_data_fet_new['Process'] = 'Instagram'
        instagram_data_fet_new = instagram_data_fet_new[(instagram_data_fet_new['Link'].isnull()) == False]
        st.write("Instagram Data:")
        st.dataframe(instagram_data_fet_new)
        
    # Process LinkedIn file
    # Checking the condition if the file is uploaded or not
    if uploaded_file_likedin is not None:
        linkedin = pd.ExcelFile(uploaded_file_likedin)
        linkedin_data_FET = linkedin.parse(linkedin.sheet_names[1])
        linkedin_data_FET.columns = linkedin_data_FET.columns.str.strip()
        linkedin_data_FET.columns = [col + ' Linkedin ' for col in linkedin_data_FET.columns.str.strip()]
        linkedin_data_FET_new = linkedin_data_FET[['Link Linkedin ',
                                           'Current Status Linkedin ',
                                           'LOB Linkedin ',
                                           'Name Linkedin ',
                                           'RTN Linkedin ',
                                           'Type Linkedin ',
                                           'Sentiment Linkedin ',
                                           'Circle Linkedin ',
                                           'Network/Non Network Linkedin ',
                                           'VOC Linkedin ']]
        linkedin_data_FET_new['VOC Linkedin '] = linkedin_data_FET_new['VOC Linkedin '].str.strip()
        # linkedin data renaming
        linkedin_data_FET_new.rename(columns={'Link Linkedin ': 'Link',
                                 'Current Status Linkedin ': 'Case Status',
                                  'LOB Linkedin ': 'Lob',
                                  'Name Linkedin ': 'Customer Name',
                                  'RTN Linkedin ': 'Customer Phone',
                                  'Type Linkedin ': 'Type',
                                  'Sentiment Linkedin ': 'Sentiment',
                                  'Circle Linkedin ': 'Circle',
                                  'Network/Non Network Linkedin ': 'Network Type',
                                  'VOC Linkedin ': 'customer VOC'}, inplace=True)
        linkedin_data_FET_new['Process'] = 'Linkedin' 
        linkedin_data_FET_new = linkedin_data_FET_new[(linkedin_data_FET_new['Link'].isnull()) == False]
        st.write("LinkedIn Data:")
        st.dataframe(linkedin_data_FET_new)
        
        
    # Final dump creation by concatenating all the dataframes
    final_dump = pd.DataFrame(pd.concat([facebook_data_new,
                          linkedin_data_FET_new,
                          instagram_data_fet_new,
                          live_chat_data_new,
                          playstore_data_new,
                          twitter_data_new,
                          xpp_data_new],axis=0,ignore_index=True))
    st.write("Final Master Dump:")
    st.dataframe(final_dump)
# Streamlit app layout
st.set_page_config(page_title="Net Impact Limited Master Dump", layout="wide")
#st.title("Net Impact Limited Master Dump")



col1, col2, col3 = st.columns([0.1,4,1])
with col3:
    st.image('https://www.netimpactlimited.com/wp-content/uploads/2024/04/NetImpact-Logo-Final-Web-2.png')
with col2:
    st.subheader(f'Master Dump for Net Impact Limited')
file_uploader()
